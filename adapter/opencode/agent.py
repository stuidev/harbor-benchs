"""OpenCode adapter: keep NVM installation and loading paths consistent."""

from harbor.agents.installed.opencode import OpenCode


class OpenCodeAgent(OpenCode):
    async def exec_as_agent(self, environment, command, env=None, cwd=None, timeout_sec=None):
        # Harbor sources $HOME/.nvm/nvm.sh; prevent XDG redirection at install.
        command = 'export XDG_CONFIG_HOME="$HOME/.config"; export NVM_DIR="$HOME/.nvm"; mkdir -p "$NVM_DIR" && ' + command
        return await super().exec_as_agent(
            environment, command=command, env=env, cwd=cwd, timeout_sec=timeout_sec
        )
