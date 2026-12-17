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


def test_codex_auth_conversion(tmp_path):
    import json
    import time
    p = tmp_path / "credentials.json"
    expires = int(time.time()) + 3600
    p.write_text(json.dumps(dict(access_token="access", refresh_token="refresh", account_id="account", expires_at=expires)))
    result = OpenCodeAgent._codex_auth(p)["openai"]
    assert result == dict(type="oauth", access="access", refresh="refresh", accountId="account", expires=expires*1000)


def test_expired_codex_credentials_rejected(tmp_path):
    import json
    import pytest
    p = tmp_path / "credentials.json"
    p.write_text(json.dumps(dict(access_token="a", refresh_token="r", account_id="id", expires_at=1)))
    with pytest.raises(ValueError, match="Refresh Codex credentials"):
        OpenCodeAgent._codex_auth(p)


def test_auth_not_in_collected_logs(tmp_path):
    import json
    import time
    p = tmp_path / "credentials.json"
    p.write_text(json.dumps(dict(access_token="a", refresh_token="r", account_id="id", expires_at=time.time()+3600)))
    agent = object.__new__(OpenCodeAgent)
    agent._codex_credentials_file = str(p)
    agent.model_name = "openai/gpt-6.1-sol"
    environment = type("Environment", (), {"upload_file": AsyncMock()})()
    with patch.object(OpenCode, "configure", new_callable=AsyncMock), patch.object(agent, "exec_as_agent", new_callable=AsyncMock) as execute:
        asyncio.run(agent.configure(environment))
    assert environment.upload_file.await_args.kwargs["target_path"] == "/installed-agent/opencode-auth/opencode/auth.json"
    assert "access_token" not in str(execute.call_args_list)
