import asyncio
import json
from types import SimpleNamespace
from unittest.mock import AsyncMock

from adapter.skiller_agent import SkillerAgent, SkillerOptions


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


def test_configure_starts_waiting_run(tmp_path):
    profile = tmp_path / "profile.json"
    providers = tmp_path / "providers.json"
    profile.write_text('{"llm": {"provider": "old", "model": "old"}}')
    providers.write_text('{"providers": {}}')
    from zipfile import ZipFile
    wheel = tmp_path / "skiller.whl"
    with ZipFile(wheel, "w") as archive:
        archive.writestr("skiller/application/config/providers.json", json.dumps({
            "providers": {"codex": {"enabled": True, "models": [{"model": "gpt-6-luna"}]}}
        }))
    agent = object.__new__(SkillerAgent)
    agent.model_name = "gpt-6-luna"
    agent.options = SkillerOptions(wheel=wheel, profile=profile, providers=providers)
    agent.exec_as_agent = AsyncMock(side_effect=[
        SimpleNamespace(return_code=0),
        SimpleNamespace(return_code=0, stdout="/root"),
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
    assert agent._run_id == "new-run"
    assert agent._execute_cli.await_args.args[1] == [
        "run", "/installed-agent/skiller/harbor-agent.yaml",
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


def usage_response(usages):
    return {
        "run_id": "run-test", "ok": True, "status": "OK",
        "usages": [{"sequence": i + 1, "usage": u} for i, u in enumerate(usages)],
    }


def test_usage_maps_tokens_without_adding_cache():
    from harbor.models.agent.context import AgentContext
    agent = object.__new__(SkillerAgent)
    agent._run_id = "run-test"
    agent._execute_cli = AsyncMock(return_value=usage_response([
        {"prompt_tokens": 100, "cache_read_tokens": 80, "output_tokens": 12,
         "cache_write_tokens": 10, "estimated_system_tokens": 20},
        {"prompt_tokens": 200, "cache_read_tokens": 150, "output_tokens": 8},
    ]))
    context = AgentContext()
    asyncio.run(agent._collect_usage(object(), context))
    assert context.n_input_tokens == 300
    assert context.n_cache_tokens == 230
    assert context.n_output_tokens == 20
    assert context.cost_usd is None
    assert agent._execute_cli.await_args.args[1] == ["agent", "usage", "run-test"]


def test_usage_missing_partial_and_zero():
    from harbor.models.agent.context import AgentContext
    agent = object.__new__(SkillerAgent)
    agent._run_id = "run-test"
    for usages, expected in (
        ([], (None, None, None)),
        ([{"prompt_tokens": 0, "cache_read_tokens": 0, "output_tokens": 0}], (0, 0, 0)),
        ([{"prompt_tokens": 10, "output_tokens": 2},
          {"prompt_tokens": 20, "cache_read_tokens": 5}], (30, None, None)),
    ):
        agent._execute_cli = AsyncMock(return_value=usage_response(usages))
        context = AgentContext()
        asyncio.run(agent._collect_usage(object(), context))
        assert (context.n_input_tokens, context.n_cache_tokens, context.n_output_tokens) == expected


def test_usage_rejects_malformed_without_partial_updates():
    import pytest
    from harbor.models.agent.context import AgentContext
    agent = object.__new__(SkillerAgent)
    agent._run_id = "run-test"
    for response in (
        {**usage_response([]), "ok": False},
        {**usage_response([]), "run_id": "other"},
        usage_response([{"prompt_tokens": -1}]),
        usage_response([{"prompt_tokens": True}]),
        {**usage_response([{}, {}]), "usages": [
            {"sequence": 1, "usage": {}}, {"sequence": 1, "usage": {}}]},
    ):
        agent._execute_cli = AsyncMock(return_value=response)
        context = AgentContext()
        with pytest.raises(ValueError):
            asyncio.run(agent._collect_usage(object(), context))
        assert context.is_empty()


def test_run_collects_usage_after_success_failure_and_cancellation(tmp_path):
    import pytest
    from harbor.models.agent.context import AgentContext
    for failure in (None, RuntimeError("delivery failed"), asyncio.CancelledError()):
        agent = object.__new__(SkillerAgent)
        agent._run_id = "run-test"
        agent._prompt_template_path = None
        agent.logs_dir = tmp_path
        agent._execute_cli = AsyncMock(side_effect=(
            [{"accepted": True}, WAIT, usage_response([{"prompt_tokens": 15}])]
            if failure is None else [failure, usage_response([{"prompt_tokens": 15}])]
        ))
        context = AgentContext()
        if failure is None:
            asyncio.run(agent.run("task", object(), context))
        else:
            with pytest.raises(type(failure)):
                asyncio.run(agent.run("task", object(), context))
        assert context.n_input_tokens == 15


def test_usage_failure_does_not_mask_task_error(tmp_path):
    import pytest
    from harbor.models.agent.context import AgentContext
    agent = object.__new__(SkillerAgent)
    agent._run_id = "run-test"
    agent._prompt_template_path = None
    agent.logs_dir = tmp_path
    agent._execute_cli = AsyncMock(side_effect=[RuntimeError("original"), ValueError("bad usage")])
    with pytest.raises(RuntimeError, match="original"):
        asyncio.run(agent.run("task", object(), AgentContext()))
    assert "ValueError" in (tmp_path / "usage.error.txt").read_text()
