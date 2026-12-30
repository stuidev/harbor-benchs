"""Harbor installed-agent adapter for Skiller's conversational flow."""

import asyncio
import json
import shlex
from pathlib import Path
from tempfile import TemporaryDirectory

from adapter.skiller.providers import load_provider_catalog, resolve_provider
from adapter.skiller.credentials import upload_providers
from adapter.skiller.usage import map_usage, turn_interval

from harbor.agents.installed.base import BaseInstalledAgent, with_prompt_template
from harbor.agents.options import InstalledAgentOptions
from harbor.environments.base import BaseEnvironment
from harbor.models.agent.context import AgentContext
from pydantic import Field

REMOTE_DIR = "/installed-agent/skiller"
SKILLER = f"{REMOTE_DIR}/venv/bin/skiller"
FLOW = Path(__file__).resolve().parents[2] / "harness" / "sk-harbor" / "sk-harbor.yaml"


class SkillerOptions(InstalledAgentOptions):
    input_wait: bool = Field(default=False, description="Use separate input wait (feature/tools); set false for b58/b59 releases.")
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
        self._input_wait = self.options.input_wait
        catalog = load_provider_catalog(self.options.wheel, self.options.providers)
        provider = resolve_provider(self.model_name, catalog)
        profile = json.loads(self.options.profile.read_text())
        profile["llm"]["provider"] = provider
        profile["llm"]["model"] = self.model_name
        with TemporaryDirectory() as directory:
            effective_profile = Path(directory) / "profile.json"
            effective_profile.write_text(json.dumps(profile, indent=2))
            await environment.upload_file(effective_profile, f"{REMOTE_DIR}/profile.json")
        # Never copy the developer's home; only explicitly selected credentials.
        for source, target in (
            (FLOW, f"{REMOTE_DIR}/sk-harbor.yaml"),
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
        await upload_providers(
            environment, self.exec_as_agent, catalog, provider, providers, target, REMOTE_DIR
        )
        started = await self._execute_cli(environment, ["run", f"{REMOTE_DIR}/sk-harbor.yaml"], "start")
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
            await self._run_turn(instruction, environment, context)
        except BaseException:
            # Harbor cancels run() on timeout; ask Skiller to interrupt its turn.
            cleanup = asyncio.create_task(self._finish_interrupted_turn(environment, context))
            try:
                await asyncio.shield(cleanup)
            except asyncio.CancelledError:
                await cleanup
            except Exception as exc:
                self.logs_dir.mkdir(parents=True, exist_ok=True)
                (self.logs_dir / "cleanup.error.txt").write_text(type(exc).__name__)
            raise

    async def _finish_interrupted_turn(self, environment, context):
        try:
            await self._interrupt_turn(environment)
        finally:
            after = getattr(self, "_usage_after", None)
            if context is not None and after is not None:
                try:
                    status = await asyncio.wait_for(
                        self._execute_cli(environment, ["status", self._run_id], "interrupted-status"),
                        timeout=15,
                    )
                    until = status.get("last_event_sequence")
                    if type(until) is not int or until < after:
                        raise ValueError("Invalid interrupted usage boundary")
                    await asyncio.wait_for(
                        self._collect_usage(environment, context, after, until), timeout=30
                    )
                    self._usage_after = None
                except Exception as exc:
                    self.logs_dir.mkdir(parents=True, exist_ok=True)
                    (self.logs_dir / "usage.error.txt").write_text(
                        f"Interrupted usage unavailable: {type(exc).__name__}\n"
                    )

    async def _run_turn(self, instruction, environment, context):
        self._usage_after = None
        if context is not None:
            status = await self._execute_cli(
                environment, ["status", self._run_id], "before-turn-status"
            )
            after = status.get("last_event_sequence")
            if type(after) is not int or after < 0:
                raise ValueError("Invalid initial usage boundary")
            self._usage_after = after
        separate_wait = getattr(self, "_input_wait", False)
        delivery = await self._execute_cli(
            environment,
            ["input", "receive", self._run_id, "--text", instruction]
            + ([] if separate_wait else ["--wait"]),
            "turn",
        )
        if delivery.get("accepted") is not True:
            raise RuntimeError("Skiller rejected the task instruction")
        if separate_wait:
            cursor = delivery.get("sequence_after")
            if delivery.get("run_id") != self._run_id or type(cursor) is not int or cursor < 0:
                raise ValueError("Invalid input delivery cursor or run")
            self._usage_after = cursor
            delivery = await self._execute_cli(
                environment,
                ["input", "wait", self._run_id, "--after", str(cursor)],
                "wait",
            )
        try:
            result = await self._execute_cli(environment, ["status", self._run_id], "status")
            if result.get("status") != "WAITING" or result.get("wait_type") != "input":
                raise RuntimeError("Skiller did not return to input wait after the task")
            if result.get("prompt") != "Task instruction":
                raise RuntimeError("Skiller returned to an unexpected input step")
        finally:
            if context is not None:
                try:
                    after, until = turn_interval(delivery, self._run_id)
                    await asyncio.wait_for(
                        self._collect_usage(environment, context, after, until), timeout=30
                    )
                    self._usage_after = None
                except Exception as exc:
                    self.logs_dir.mkdir(parents=True, exist_ok=True)
                    (self.logs_dir / "usage.error.txt").write_text(
                        f"Usage unavailable: {type(exc).__name__}\n"
                    )

    async def _interrupt_turn(self, environment):
        await self._execute_cli(
            environment, ["agent", "interrupt", self._run_id], "interrupt"
        )

    async def _collect_usage(
        self, environment: BaseEnvironment, context: AgentContext, after: int, until: int
    ) -> None:
        response = await self._execute_cli(
            environment,
            ["agent", "usage", self._run_id, "--after", str(after), "--until", str(until)],
            f"usage-{after}-{until}",
        )
        usage = map_usage(response, run_id=self._run_id, after=after, until=until)
        context.n_input_tokens = usage.n_input_tokens
        context.n_cache_tokens = usage.n_cache_tokens
        context.n_output_tokens = usage.n_output_tokens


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
