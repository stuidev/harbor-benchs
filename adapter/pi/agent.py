"""Pi adapter: consistent NVM directory on XDG-enabled task images."""

from harbor.agents.installed.pi import Pi


class PiAgent(Pi):
    async def exec_as_agent(self, environment, command, env=None, cwd=None, timeout_sec=None):
        # Upstream Harbor later sources $HOME/.nvm/nvm.sh.
        # Export before installation to prevent XDG path redirection.
        command = "export NVM_DIR=\"$HOME/.nvm\"; mkdir -p \"$NVM_DIR\" && " + command
        return await super().exec_as_agent(
            environment, command=command, env=env, cwd=cwd, timeout_sec=timeout_sec
        )
