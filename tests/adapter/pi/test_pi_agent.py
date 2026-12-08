from unittest.mock import AsyncMock, patch
import asyncio

from adapter.pi.agent import PiAgent
from harbor.agents.installed.pi import Pi


def test_pi_nvm_path_and_forwarding():
    agent = object.__new__(PiAgent)
    environment = object()
    with patch.object(Pi, "exec_as_agent", new_callable=AsyncMock) as parent:
        asyncio.run(agent.exec_as_agent(environment, "true", timeout_sec=12))
    parent.assert_awaited_once_with(
        environment,
        command='export NVM_DIR="$HOME/.nvm"; mkdir -p "$NVM_DIR" && true',
        env=None, cwd=None, timeout_sec=12,
    )
