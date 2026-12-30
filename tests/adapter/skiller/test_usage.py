import asyncio
from unittest.mock import AsyncMock

import pytest
from harbor.models.agent.context import AgentContext

from adapter.skiller.agent import SkillerAgent
from adapter.skiller.usage import map_usage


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


WAIT = {"status": "WAITING", "wait_type": "input", "prompt": "Task instruction"}


def test_repeated_turns_use_distinct_usage_intervals():
    agent = object.__new__(SkillerAgent)
    agent._run_id = "r"
    agent._prompt_template_path = None
    agent._execute_cli = AsyncMock()
    for cursor in (10, 20):
        export = response({"prompt_tokens": cursor})
        export["usages"][0]["sequence"] = cursor + 1
        agent._execute_cli.side_effect = [
            {"sequence_after": cursor}, {**WAIT, "sequence_until": cursor + 10}, export,
        ]
        context = AgentContext()
        asyncio.run(agent.run("task", object(), context))
        assert context.n_input_tokens == cursor
        assert agent._execute_cli.await_args.args[1] == [
            "agent", "usage", "r", "--after", str(cursor), "--until", str(cursor + 10)
        ]


def test_usage_error_does_not_fail_completed_turn():
    agent = object.__new__(SkillerAgent)
    agent._run_id = "r"
    agent._prompt_template_path = None
    agent._execute_cli = AsyncMock(side_effect=[
        {"sequence_after": 0}, {**WAIT, "sequence_until": 9}, RuntimeError("Unavailable"),
    ])
    context = AgentContext()
    asyncio.run(agent.run("task", object(), context))
    assert context.is_empty()
    assert agent._execute_cli.await_count == 3
