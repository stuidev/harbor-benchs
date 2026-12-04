"""Harbor installed-agent adapter for Skiller's conversational flow."""

import asyncio
import json
import shlex
from pathlib import Path
from tempfile import TemporaryDirectory

from adapter.model_provider import load_provider_catalog, resolve_provider

from harbor.agents.installed.base import BaseInstalledAgent, with_prompt_template
from harbor.agents.options import InstalledAgentOptions
from harbor.environments.base import BaseEnvironment
from harbor.models.agent.context import AgentContext
from pydantic import Field

REMOTE_DIR = "/installed-agent/skiller"
SKILLER = f"{REMOTE_DIR}/venv/bin/skiller"
FLOW = Path(__file__).resolve().parents[1] / "harness" / "harbor-agent.yaml"


class SkillerOptions(InstalledAgentOptions):
    wheel: Path = Field(description="Local Skiller wheel to install in the sandbox.")
    profile: Path = Field(description="Explicit agent profile for this evaluation.")
    providers: Path = Field(description="Provider catalog for the sandbox.")


class SkillerAgent(BaseInstalledAgent):
    options_model = SkillerOptions

    @staticmethod
    def name() -> str:
        return "skiller"

    def get_version_command(self) -> str:
        python = f"{REMOTE_DIR}/venv/bin/python"
        return f'{python} -c \'import importlib.metadata; print(importlib.metadata.version("skiller"))\''

    async def install(self, environment: BaseEnvironment) -> None:
        wheel = self.options.wheel.resolve(strict=True)
        if wheel.suffix != ".whl":
            raise ValueError("wheel must reference a .whl file")
        await self.exec_as_root(
            environment,
            command="apt-get update -qq && apt-get install -y -qq python3 python3-venv",
        )
        await environment.upload_file(wheel, f"/installed-agent/{wheel.name}")
        command = (
            f"python3 -m venv {REMOTE_DIR}/venv && "
            "env -u PIP_INDEX_URL -u PIP_EXTRA_INDEX_URL "
            "-u PIP_NO_INDEX -u PIP_FIND_LINKS PIP_CONFIG_FILE=/dev/null "
            f"{REMOTE_DIR}/venv/bin/pip install --index-url https://pypi.org/simple "
            f"{shlex.quote('/installed-agent/' + wheel.name)}"
        )
        result = await self.exec_as_agent(environment, command=command)
        if result.return_code != 0:
            raise RuntimeError(f"Skiller installation failed: {result.stderr}")

    async def configure(self, environment: BaseEnvironment) -> None:
        if not self.model_name:
            raise ValueError("Select a model explicitly with -m")
        catalog = load_provider_catalog(self.options.wheel, self.options.providers)
        provider = resolve_provider(self.model_name, catalog)
        profile = json.loads(self.options.profile.read_text())
        profile["llm"]["provider"] = provider
        profile["llm"]["model"] = self.model_name
        with TemporaryDirectory() as directory:
            effective_profile = Path(directory) / "profile.json"
            effective_profile.write_text(json.dumps(profile, indent=2))
            await environment.upload_file(effective_profile, f"{REMOTE_DIR}/profile.json")
        # Never copy the developer's home or credentials into a task sandbox.
        for source, target in (
            (FLOW, f"{REMOTE_DIR}/harbor-agent.yaml"),
            (FLOW.with_name("system.md"), f"{REMOTE_DIR}/system.md"),
        ):
            await environment.upload_file(source.resolve(strict=True), target)
        command = 'mkdir -p "$HOME/.skiller/settings"'
        result = await self.exec_as_agent(environment, command=command)
        if result.return_code != 0:
            raise RuntimeError("Could not prepare Skiller settings directory")
        home = await self.exec_as_agent(environment, command='printf "%s" "$HOME"')
        if home.return_code != 0 or not home.stdout.startswith("/"):
            raise RuntimeError("Could not resolve sandbox agent home")
        providers = self.options.providers.resolve(strict=True)
        target = f"{home.stdout}/.skiller/settings/providers.json"
        await environment.upload_file(providers, target)
        started = await self._execute_cli(environment, ["run", f"{REMOTE_DIR}/harbor-agent.yaml"], "start")
        self._require_input_wait(started)
        run_id = started.get("run_id")
        if not isinstance(run_id, str) or not run_id:
            raise RuntimeError("Skiller did not return a run_id")
        self._run_id = run_id

    @with_prompt_template
    async def run(
        self, instruction: str, environment: BaseEnvironment, context: AgentContext
    ) -> None:
        try:
            delivery = await self._execute_cli(
                environment,
                ["input", "receive", self._run_id, "--text", instruction, "--wait"],
                "turn",
            )
            if delivery.get("accepted") is not True:
                raise RuntimeError("Skiller rejected the task instruction")
            result = await self._execute_cli(environment, ["status", self._run_id], "status")
            if result.get("status") != "WAITING" or result.get("wait_type") != "input":
                raise RuntimeError("Skiller did not return to input wait after the task")
            if result.get("prompt") != "Task instruction":
                raise RuntimeError("Skiller returned to an unexpected input step")
        finally:
            # Harbor may cancel run() at the agent deadline. Preserve persisted
            # usage even if delivery/status fails; telemetry must not mask that error.
            if context is not None:
                try:
                    await asyncio.wait_for(self._collect_usage(environment, context), timeout=30)
                except Exception as exc:
                    self.logs_dir.mkdir(parents=True, exist_ok=True)
                    (self.logs_dir / "usage.error.txt").write_text(
                        f"Usage unavailable: {type(exc).__name__}\n"
                    )

    async def _collect_usage(
        self, environment: BaseEnvironment, context: AgentContext
    ) -> None:
        response = await self._execute_cli(
            environment, ["agent", "usage", self._run_id], "usage"
        )
        if response.get("ok") is not True or response.get("status") != "OK":
            raise ValueError("Skiller usage query did not succeed")
        if response.get("run_id") != self._run_id:
            raise ValueError("Usage belongs to another run")
        items = response.get("usages")
        if not isinstance(items, list):
            raise ValueError("Invalid usage list")
        seen = set()
        usages = []
        for item in items:
            if not isinstance(item, dict):
                raise ValueError("Invalid usage item")
            sequence = item.get("sequence")
            if type(sequence) is not int or sequence < 0 or sequence in seen:
                raise ValueError("Invalid or duplicate usage sequence")
            seen.add(sequence)
            usage = item.get("usage")
            if not isinstance(usage, dict):
                raise ValueError("Invalid usage counters")
            usages.append(usage)

        totals = {}
        for target, source in (
            ("n_input_tokens", "prompt_tokens"),
            ("n_cache_tokens", "cache_read_tokens"),
            ("n_output_tokens", "output_tokens"),
        ):
            values = [usage.get(source) for usage in usages]
            if any(v is not None and (type(v) is not int or v < 0) for v in values):
                raise ValueError("Invalid token count")
            # A missing counter in any call means the full total is unknown.
            totals[target] = (
                sum(values) if values and all(v is not None for v in values) else None
            )
        for key, value in totals.items():
            setattr(context, key, value)
        # prompt_tokens already includes cache. Do not add cache_read/write or
        # estimated_system_tokens. Skiller LLMUsage does not report USD costs.


    async def _execute_cli(
        self, environment: BaseEnvironment, arguments: list[str], log_name: str
    ) -> dict[str, object]:
        command = shlex.join([SKILLER, *arguments])
        result = await self.exec_as_agent(environment, command=command)
        self.logs_dir.mkdir(parents=True, exist_ok=True)
        (self.logs_dir / f"{log_name}.json").write_text(result.stdout)
        (self.logs_dir / f"{log_name}.stderr.txt").write_text(result.stderr or "")
        if result.return_code != 0:
            raise RuntimeError(f"Skiller {log_name} failed; see agent/{log_name}.stderr.txt")
        return self._parse_cli_response(result.stdout)

    @staticmethod
    def _parse_cli_response(stdout: str) -> dict[str, object]:
        # Watched commands print runtime events before the final pretty JSON.
        lines = stdout.splitlines()
        for index, line in enumerate(lines):
            if line != "{":
                continue
            try:
                response = json.loads("\n".join(lines[index:]))
            except json.JSONDecodeError:
                continue
            if isinstance(response, dict):
                return response
        raise RuntimeError("Skiller did not return a final JSON object")

    @staticmethod
    def _require_input_wait(response: dict[str, object]) -> None:
        if (
            response.get("status") == "WAITING"
            and response.get("prompt") == "Task instruction"
            and response.get("wait_type") == "input"
        ):
            return
        raise RuntimeError(
            "Expected Skiller WAITING at ask_user/input, "
            f"got {response.get('status')}/{response.get('current')}/{response.get('wait_type')}"
        )
