import asyncio
from unittest.mock import AsyncMock

import pytest
from harbor.models.agent.context import AgentContext

from adapter.skiller.agent import SkillerAgent
from adapter.skiller.usage import map_usage, turn_interval


def response(*usages):
    return {"ok": True, "status": "OK", "run_id": "r", "usages": [
        {"sequence": i + 11, "usage": u} for i, u in enumerate(usages)
    ]}


def test_mapping():
    usage = map_usage(response(
        {"prompt_tokens": 100, "cache_read_tokens": 80, "output_tokens": 10,
         "cache_write_tokens": 20, "estimated_system_tokens": 30},
        {"prompt_tokens": 200, "cache_read_tokens": 150, "output_tokens": 5},
    ), run_id="r", after=10, until=12)
    assert (usage.n_input_tokens, usage.n_cache_tokens, usage.n_output_tokens) == (300, 230, 15)
    assert usage.cost_usd is None


@pytest.mark.parametrize("items,expected", [
    ([], (None, None, None)),
    ([{"prompt_tokens": 0, "cache_read_tokens": 0, "output_tokens": 0}], (0, 0, 0)),
    ([{"prompt_tokens": 10}, {"prompt_tokens": 20, "output_tokens": 5}], (30, None, None)),
])
def test_missing_and_zero(items, expected):
    usage = map_usage(response(*items), run_id="r", after=10, until=20)
    assert (usage.n_input_tokens, usage.n_cache_tokens, usage.n_output_tokens) == expected


@pytest.mark.parametrize("payload", [
    {**response(), "ok": False}, {**response(), "run_id": "other"},
    response({"prompt_tokens": -1}), response({"prompt_tokens": True}),
    {**response(), "usages": [{"sequence": 10, "usage": {}}]},
    {**response(), "usages": [{"sequence": 21, "usage": {}}]},
    {**response(), "usages": [{"sequence": 11, "usage": {}}] * 2},
])
def test_bad_usage(payload):
    with pytest.raises(ValueError):
        map_usage(payload, run_id="r", after=10, until=20)


def delivery(after=10, until=20):
    return {"accepted": True, "wait_results": [
        {"run_id": "r", "sequence_after": after, "sequence_until": until}
    ]}


@pytest.mark.parametrize("payload", [
    {}, {"wait_results": []}, delivery(None, 20), delivery(20, 10), delivery(True, 20),
    {"wait_results": [{"run_id": "other", "sequence_after": 10, "sequence_until": 20}]},
])
def test_invalid_interval(payload):
    with pytest.raises(ValueError):
        turn_interval(payload, "r")


def test_repeated_run_calls_use_wait_boundaries(tmp_path):
    agent = object.__new__(SkillerAgent)
    agent._run_id = "r"
    agent._prompt_template_path = None
    agent.logs_dir = tmp_path
    wait = {"status": "WAITING", "wait_type": "input", "prompt": "Task instruction"}
    second = response({"prompt_tokens": 200})
    second["usages"][0]["sequence"] = 21
    agent._execute_cli = AsyncMock(side_effect=[
        {"last_event_sequence": 10}, delivery(10, 20), wait, response({"prompt_tokens": 100}),
        {"last_event_sequence": 20}, delivery(20, 30), wait, second,
    ])
    first_context, second_context = AgentContext(), AgentContext()
    asyncio.run(agent.run("first", object(), first_context))
    asyncio.run(agent.run("second", object(), second_context))
    assert first_context.n_input_tokens == 100
    assert second_context.n_input_tokens == 200
    calls = agent._execute_cli.await_args_list
    assert calls[3].args[1] == ["agent", "usage", "r", "--after", "10", "--until", "20"]
    assert calls[7].args[1] == ["agent", "usage", "r", "--after", "20", "--until", "30"]


def test_status_error_preserved_and_usage_collected(tmp_path):
    agent = object.__new__(SkillerAgent)
    agent._run_id = "r"
    agent._prompt_template_path = None
    agent.logs_dir = tmp_path
    agent._execute_cli = AsyncMock(side_effect=[
        {"last_event_sequence": 10}, delivery(), RuntimeError("original"), response({"prompt_tokens": 7}),
    ])
    agent._interrupt_turn = AsyncMock()
    context = AgentContext()
    with pytest.raises(RuntimeError, match="original"):
        asyncio.run(agent.run("task", object(), context))
    assert context.n_input_tokens == 7


def test_missing_wait_interval_never_queries_cumulative_usage(tmp_path):
    agent = object.__new__(SkillerAgent)
    agent._run_id = "r"
    agent._prompt_template_path = None
    agent.logs_dir = tmp_path
    agent._execute_cli = AsyncMock(side_effect=[
        {"last_event_sequence": 10}, {"accepted": True}, {"status": "WAITING", "wait_type": "input", "prompt": "Task instruction"},
    ])
    context = AgentContext()
    asyncio.run(agent.run("task", object(), context))
    assert context.is_empty()
    assert agent._execute_cli.await_count == 3
    assert (tmp_path / "usage.error.txt").exists()


def test_separate_wait_uses_delivery_cursor(tmp_path):
    agent = object.__new__(SkillerAgent)
    agent._run_id = "r"
    agent._input_wait = True
    agent._prompt_template_path = None
    agent.logs_dir = tmp_path
    wait = {"run_id": "r", "sequence_after": 11, "sequence_until": 20,
            "status": "WAITING", "wait_type": "input", "prompt": "Task instruction"}
    usage = response({"prompt_tokens": 9})
    usage["usages"][0]["sequence"] = 12
    agent._execute_cli = AsyncMock(side_effect=[
        {"last_event_sequence": 10},
        {"accepted": True, "run_id": "r", "sequence_after": 11},
        wait, wait, usage,
    ])
    context = AgentContext()
    asyncio.run(agent.run("task", object(), context))
    calls = agent._execute_cli.await_args_list
    assert calls[1].args[1] == ["input", "receive", "r", "--text", "task"]
    assert calls[2].args[1] == ["input", "wait", "r", "--after", "11"]
    assert calls[4].args[1] == ["agent", "usage", "r", "--after", "11", "--until", "20"]
    assert context.n_input_tokens == 9


def test_direct_wait_interval():
    assert turn_interval({"run_id": "r", "sequence_after": 3, "sequence_until": 9}, "r") == (3, 9)
