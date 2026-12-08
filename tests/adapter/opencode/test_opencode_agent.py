import asyncio
import subprocess
from unittest.mock import AsyncMock, patch

from adapter.opencode.agent import OpenCodeAgent
from harbor.agents.installed.opencode import OpenCode


def test_nvm_path_and_forwarding(tmp_path):
    agent = object.__new__(OpenCodeAgent)
    environment = object()
    env = {"EXAMPLE": "value"}
    with patch.object(OpenCode, "exec_as_agent", new_callable=AsyncMock) as parent:
        parent.return_value = "ok"
        result = asyncio.run(agent.exec_as_agent(
            environment, "printf test", env=env, cwd="/app", timeout_sec=12
        ))
    assert result == "ok"
    parent.assert_awaited_once_with(
        environment,
        command='export XDG_CONFIG_HOME="$HOME/.config"; export NVM_DIR="$HOME/.nvm"; mkdir -p "$NVM_DIR" && printf test',
        env=env, cwd="/app", timeout_sec=12,
    )
    command = parent.await_args.kwargs["command"]
    run = subprocess.run(
        ["bash", "-c", command],
        env={"HOME": str(tmp_path), "PATH": "/usr/bin:/bin",
             "XDG_CONFIG_HOME": str(tmp_path / "other")},
        capture_output=True, text=True, check=True,
    )
    assert run.stdout == "test"
    assert (tmp_path / ".nvm").is_dir()
