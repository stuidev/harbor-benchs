"""Opt-in Harbor/Docker tests for Skiller b61+ with a live DeepSeek account.

From the repository root with Harbor on PATH and SKILLER_DEEPSEEK_API_KEY set:
SKILLER_E2E_WHEEL=/absolute/path/to/wheel python -m pytest -q tests/adapter/skiller/test_e2e.py
"""

import json
import os
import subprocess
from pathlib import Path
from uuid import uuid4

import pytest

ROOT = Path(__file__).resolve().parents[3]
WHEEL = os.getenv("SKILLER_E2E_WHEEL")
pytestmark = pytest.mark.skipif(not WHEEL, reason="live Harbor tests require SKILLER_E2E_WHEEL")


@pytest.mark.parametrize("case", ["hello-world", "delay-success", "delay-timeout"])
def test_skiller_turn(case):
    timeout = case == "delay-timeout"
    task = "hello-world" if case == "hello-world" else "delay"
    job = f"e2e-skiller-{case}-{uuid4().hex[:10]}"
    jobs = Path(os.getenv("SKILLER_E2E_JOBS", ROOT / "jobs")).resolve()
    subprocess.run(
        [
            "harbor", "run", "-p", f"tests/task/{task}", "--jobs-dir", str(jobs), "--job-name", job,
            "-a", "adapter.skiller.agent:SkillerAgent", "-m", "deepseek-flash",
            "--ak", f"wheel={Path(WHEEL).resolve(strict=True)}",
            "--ak", "profile=harness/sk-harbor/profile.json",
            "--ak", "providers=harness/sk-harbor/providers.json",
            "--ae", "SKILLER_DEEPSEEK_API_KEY=${SKILLER_DEEPSEEK_API_KEY}",
            "--allow-agent-host", "api.deepseek.com", "--cpus", "limit", "--memory", "limit",
            "-k", "1", "-n", "1", "--max-retries", "0",
            "--agent-timeout-multiplier", "0.25" if timeout else "1",
        ],
        cwd=ROOT, env={**os.environ, "PYTHONPATH": str(ROOT)}, check=True,
    )
    check_trial(jobs / job, timeout)


def check_trial(job, timeout):
    (result_path,) = job.glob("*/result.json")
    result = json.loads(result_path.read_text())
    agent = result_path.parent / "agent"
    assert result["reward_valid"]
    assert result["verifier_result"]["rewards"]["reward"] == (0 if timeout else 1)
    if timeout:
        assert result["exception_info"]["exception_type"] == "AgentTimeoutError"
        assert json.loads((agent / "interrupt.json").read_text())["enqueued"]
    else:
        assert result["exception_info"] is None
        assert not (agent / "interrupt.json").exists()
        assert json.loads((agent / "wait.json").read_text())["status"] == "WAITING"
