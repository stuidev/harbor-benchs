import json
from pathlib import Path

import yaml

ROOT = Path(__file__).parents[1]
BENCH = ROOT / "agents/bench"


def test_bench_returns_to_input_wait():
    flow = yaml.safe_load((BENCH / "bench.yaml").read_text())
    waiting, agent = flow["steps"]
    assert flow["start"] == waiting["wait_input"]
    assert waiting["next"] == agent["agent"]
    assert agent["next"] == waiting["wait_input"]
    assert agent["tools"] == ["shell", "files"]
    assert "{{flow.run_id}}" not in agent["task"]
    for reference in agent["instructions"]:
        assert (BENCH / reference).is_file()
    assert (BENCH / agent["config"]["file"]).is_file()
    assert (BENCH / agent["system"]["file"]).is_file()


def test_profile_selects_model_and_limits_access():
    profile = json.loads((BENCH / "profile.json").read_text())
    assert profile["llm"] == {"provider": "codex", "model": "gpt-6.1-sol"}
    shell = profile["tools"]["shell"]
    assert shell["allowlist_enabled"] is True
    assert "docker" in shell["allowed_commands"]
    assert "/" not in shell["allowed_paths"]
    assert profile["tools"]["files"]["write"] == [
        "{{flow.dir}}/../../jobs", "{{flow.dir}}/../../logs",
    ]


def test_identity_requires_user_supplied_run_id():
    identity = (BENCH / "system.md").read_text()
    assert "# Identity" in identity
    assert "Ask the user for your supervisor run ID" in identity
    assert "Do not assume Skiller or Hard12" in identity
