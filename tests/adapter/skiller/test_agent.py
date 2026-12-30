from pathlib import Path
import asyncio
import json
from types import SimpleNamespace
from unittest.mock import AsyncMock

from adapter.skiller.agent import SkillerAgent, SkillerOptions


WAIT = {"status": "WAITING", "prompt": "Task instruction", "wait_type": "input"}


def test_expected_input_wait():
    SkillerAgent._require_input_wait(WAIT)
    for response in (
        {"status": "SUCCEEDED"},
        {"status": "FAILED"},
        {**WAIT, "prompt": "Another question"},
        {**WAIT, "wait_type": "webhook"},
    ):
        try:
            SkillerAgent._require_input_wait(response)
        except RuntimeError:
            continue
        raise AssertionError(f"Unexpected state accepted: {response}")


def test_turn_delivers_instruction_then_checks_status(tmp_path):
    agent = object.__new__(SkillerAgent)
    agent._run_id = "run-test"
    agent._prompt_template_path = None
    agent._execute_cli = AsyncMock(side_effect=[
        {"accepted": True}, {**WAIT, "prompt": "Task instruction"},
    ])
    asyncio.run(agent.run("Create a file; 'quoted'\nsecond line", object(), None))
    calls = agent._execute_cli.await_args_list
    assert calls[0].args[1] == [
        "input", "receive", "run-test", "--text",
        "Create a file; 'quoted'\nsecond line", "--wait",
    ]
    assert calls[1].args[1] == ["status", "run-test"]


def test_configure_starts_waiting_run(tmp_path, monkeypatch):
    profile = tmp_path / "profile.json"
    providers = tmp_path / "providers.json"
    profile.write_text('{"llm": {"provider": "old", "model": "old"}}')
    destination = "/installed-agent/skiller/secrets/openai-codex.json"
    providers.write_text(json.dumps({"providers": {"codex": {"credentials_file": destination}}}))
    credentials = tmp_path / "credentials.json"
    credentials.write_text('{"fixture": true}')
    monkeypatch.setenv("SKILLER_OPENAI_CODEX_CREDENTIALS_FILE", str(credentials))
    from zipfile import ZipFile
    wheel = tmp_path / "skiller.whl"
    with ZipFile(wheel, "w") as archive:
        archive.writestr("skiller/application/config/providers.json", json.dumps({
            "providers": {"codex": {"adapter": "codex", "enabled": True, "models": [{"model": "gpt-6-luna"}]}}
        }))
    agent = object.__new__(SkillerAgent)
    agent.model_name = "gpt-6-luna"
    agent.options = SkillerOptions(wheel=wheel, profile=profile, providers=providers)
    agent.exec_as_agent = AsyncMock(side_effect=[
        SimpleNamespace(return_code=0),
        SimpleNamespace(return_code=0, stdout="/root"),
        SimpleNamespace(return_code=0),
        SimpleNamespace(return_code=0),
    ])
    agent._execute_cli = AsyncMock(return_value={**WAIT, "run_id": "new-run"})
    uploaded_profiles = []

    async def capture_upload(source, target):
        if target.endswith("/profile.json"):
            uploaded_profiles.append(json.loads(source.read_text()))

    environment = SimpleNamespace(upload_file=AsyncMock(side_effect=capture_upload))
    asyncio.run(agent.configure(environment))
    assert uploaded_profiles[0]["llm"] == {"provider": "codex", "model": "gpt-6-luna"}
    assert json.loads(profile.read_text())["llm"]["model"] == "old"
    environment.upload_file.assert_any_await(credentials.resolve(), destination)
    environment.upload_file.assert_any_await(providers.resolve(), "/root/.skiller/settings/providers.json")
    assert agent._run_id == "new-run"
    assert agent._execute_cli.await_args.args[1] == [
        "run", "/installed-agent/skiller/sk-harbor.yaml",
    ]


def test_cli_rejects_nonzero_exit(tmp_path):
    agent = object.__new__(SkillerAgent)
    agent.logs_dir = tmp_path
    agent.exec_as_agent = AsyncMock(return_value=SimpleNamespace(
        return_code=1, stdout=json.dumps({"status": "FAILED"}), stderr="failure",
    ))
    try:
        asyncio.run(agent._execute_cli(object(), ["status", "id"], "status"))
    except RuntimeError:
        assert (tmp_path / "status.stderr.txt").read_text() == "failure"
        return
    raise AssertionError("CLI failure was not rejected")


def test_harness_layout_and_references():
    from adapter.skiller.agent import FLOW

    root = Path(__file__).parents[3]
    assert FLOW == root / "harness/sk-harbor/sk-harbor.yaml"
    flow = FLOW.read_text()
    assert "name: sk-harbor" in flow
    for name in ("profile.json", "system.md"):
        assert f'file: "./{name}"' in flow
        assert (FLOW.parent / name).is_file()
    assert (FLOW.parent / "providers.json").is_file()
    launcher = (root / "scripts/run-deepseek.sh").read_text()
    for name in ("profile.json", "providers.json"):
        assert f"harness/sk-harbor/{name}" in launcher


def test_cancel_stops_sandbox_before_propagating(tmp_path):
    agent = object.__new__(SkillerAgent)
    agent._prompt_template_path = None
    agent.logs_dir = tmp_path
    agent._run_turn = AsyncMock(side_effect=asyncio.CancelledError())
    agent._interrupt_turn = AsyncMock()
    async def check():
        try:
            await agent.run("task", object(), None)
        except asyncio.CancelledError:
            agent._interrupt_turn.assert_awaited_once()
        else:
            raise AssertionError("Cancellation swallowed")
    asyncio.run(check())


def test_normal_turn_does_not_cleanup(tmp_path):
    agent = object.__new__(SkillerAgent)
    agent._prompt_template_path = None
    agent._run_turn = AsyncMock()
    agent._interrupt_turn = AsyncMock()
    asyncio.run(agent.run("task", object(), None))
    agent._interrupt_turn.assert_not_awaited()


def test_timeout_collects_persisted_usage_after_cleanup(tmp_path):
    from harbor.models.agent.context import AgentContext
    agent = object.__new__(SkillerAgent)
    agent._prompt_template_path = None
    agent._run_id = "run-test"
    agent.logs_dir = tmp_path
    events = []

    async def execute(environment, arguments, name):
        events.append(name)
        if name == "before-turn-status":
            return {"last_event_sequence": 10}
        if name == "turn":
            await asyncio.Event().wait()
        if name == "interrupted-status":
            return {"last_event_sequence": 25}
        if name == "usage-10-25":
            return {"ok": True, "status": "OK", "run_id": "run-test", "usages": [
                {"sequence": 20, "usage": {
                    "prompt_tokens": 100, "cache_read_tokens": 80, "output_tokens": 7,
                }},
            ]}
        raise AssertionError(name)

    async def stop(environment):
        events.append("cleanup")

    agent._execute_cli = execute
    agent._interrupt_turn = stop
    context = AgentContext()

    async def check():
        try:
            await asyncio.wait_for(agent.run("task", object(), context), timeout=.02)
        except TimeoutError:
            pass
        else:
            raise AssertionError("Timeout swallowed")

    asyncio.run(check())
    assert events == ["before-turn-status", "turn", "cleanup", "interrupted-status", "usage-10-25"]
    assert context.n_input_tokens == 100
    assert context.n_cache_tokens == 80
    assert context.n_output_tokens == 7


def test_usage_failure_does_not_hide_timeout(tmp_path):
    from harbor.models.agent.context import AgentContext
    agent = object.__new__(SkillerAgent)
    agent._prompt_template_path = None
    agent._run_id = "run-test"
    agent._usage_after = 10
    agent.logs_dir = tmp_path
    agent._run_turn = AsyncMock(side_effect=asyncio.CancelledError())
    agent._interrupt_turn = AsyncMock()
    agent._execute_cli = AsyncMock(side_effect=RuntimeError("Unavailable"))

    async def check():
        try:
            await agent.run("task", object(), AgentContext())
        except asyncio.CancelledError:
            pass
        else:
            raise AssertionError("Cancellation swallowed")
    asyncio.run(check())
    assert (tmp_path / "usage.error.txt").exists()


def test_interrupt_uses_native_command():
    agent = object.__new__(SkillerAgent)
    agent._run_id = "run-test"
    agent._execute_cli = AsyncMock(return_value={"ok": True})
    environment = object()
    asyncio.run(agent._interrupt_turn(environment))
    agent._execute_cli.assert_awaited_once_with(
        environment, ["agent", "interrupt", "run-test"], "interrupt"
    )
