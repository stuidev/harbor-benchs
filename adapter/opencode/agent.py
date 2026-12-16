"""OpenCode adapter: keep NVM installation and loading paths consistent."""

import json
import os
import shlex
import tempfile
import time
from pathlib import Path

from harbor.agents.installed.opencode import OpenCode


class OpenCodeAgent(OpenCode):
    def __init__(self, *args, codex_credentials_file=None, **kwargs):
        super().__init__(*args, **kwargs)
        self._codex_credentials_file = codex_credentials_file or os.environ.get(
            "SKILLER_OPENAI_CODEX_CREDENTIALS_FILE"
        )
        if self._codex_credentials_file and (self.model_name or "").startswith("openai/"):
            # Snapshot git subprocesses can emit EPIPE on minimal task images.
            # Keep explicit caller settings, but disable snapshots for OAuth runs.
            self._opencode_config.setdefault("snapshot", False)

    @staticmethod
    def _codex_auth(path):
        data = json.loads(Path(path).expanduser().read_text())
        for field in ("access_token", "refresh_token", "account_id"):
            if not isinstance(data.get(field), str) or not data[field]:
                raise ValueError(f"Codex credential field missing: {field}")
        expires = data.get("expires_at")
        if not isinstance(expires, (int, float)) or expires <= time.time() + 600:
            raise ValueError("Refresh Codex credentials at the source before launching OpenCode")
        return {"openai": {
            "type": "oauth", "access": data["access_token"],
            "refresh": data["refresh_token"], "accountId": data["account_id"],
            "expires": int(expires * 1000),
        }}

    async def configure(self, environment):
        await super().configure(environment)
        if not self._codex_credentials_file:
            return
        if not (self.model_name or "").startswith("openai/"):
            return
        auth = self._codex_auth(self._codex_credentials_file)
        # Never put auth in logs: this directory is outside collected artifacts.
        target = "/installed-agent/opencode-auth/opencode/auth.json"
        await self.exec_as_agent(environment, "mkdir -p /installed-agent/opencode-auth/opencode && chmod 700 /installed-agent/opencode-auth /installed-agent/opencode-auth/opencode")
        with tempfile.TemporaryDirectory(prefix="harbor-opencode-auth-") as directory:
            source = Path(directory) / "auth.json"
            source.write_text(json.dumps(auth))
            source.chmod(0o600)
            await environment.upload_file(source_path=source, target_path=target)
        await self.exec_as_agent(environment, f"chmod 600 {shlex.quote(target)}")

    async def exec_as_agent(self, environment, command, env=None, cwd=None, timeout_sec=None):
        if getattr(self, "_codex_credentials_file", None) and (self.model_name or "").startswith("openai/") and env is not None and "XDG_DATA_HOME" in env:
            env = {**env, "XDG_DATA_HOME": "/installed-agent/opencode-auth"}
        # Harbor sources $HOME/.nvm/nvm.sh; prevent XDG redirection at install.
        command = 'export XDG_CONFIG_HOME="$HOME/.config"; export NVM_DIR="$HOME/.nvm"; mkdir -p "$NVM_DIR" && ' + command
        return await super().exec_as_agent(
            environment, command=command, env=env, cwd=cwd, timeout_sec=timeout_sec
        )
