"""Copy explicit host Codex credentials to the configured sandbox destination."""

import os
import shlex
from pathlib import Path, PurePosixPath


async def upload_providers(environment, exec_as_agent, catalog, provider, providers, target, remote_dir):
    definition = catalog["providers"][provider]
    if definition.get("adapter") == "codex":
        variable = "SKILLER_OPENAI_CODEX_CREDENTIALS_FILE"
        value = os.environ.get(variable, "").strip()
        if not value:
            raise ValueError(f"Set {variable} to the host credentials file path")
        source = Path(value).expanduser().resolve()
        if not source.is_file() or not os.access(source, os.R_OK):
            raise ValueError(f"{variable} must reference a readable file")
        destination = definition.get("credentials_file", "")
        remote = PurePosixPath(destination)
        if not remote.is_absolute() or ".." in remote.parts or not remote.is_relative_to(remote_dir + "/secrets") or remote == PurePosixPath(remote_dir + "/secrets"):
            raise ValueError("Codex credentials_file must be inside the sandbox secrets directory")
        directory = shlex.quote(str(remote.parent))
        result = await exec_as_agent(
            environment, command=f"umask 077; mkdir -p {directory} && chmod 700 {directory}"
        )
        if result.return_code != 0:
            raise RuntimeError("Could not prepare Codex credentials directory")
        await environment.upload_file(source, str(remote))
        result = await exec_as_agent(environment, command=f"chmod 600 {shlex.quote(str(remote))}")
        if result.return_code != 0:
            raise RuntimeError("Could not restrict Codex credentials permissions")
    # The configuration already uses sandbox paths. Never copy catalog defaults
    # into overrides or rewrite the source configuration.
    await environment.upload_file(providers, target)
