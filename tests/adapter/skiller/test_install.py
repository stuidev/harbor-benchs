import asyncio
import shlex
from types import SimpleNamespace
from unittest.mock import AsyncMock

from adapter.skiller.agent import SkillerAgent, SkillerOptions


def test_install_ignores_task_pip_configuration(tmp_path):
    wheel = tmp_path / "skiller.whl"
    wheel.touch()
    agent = object.__new__(SkillerAgent)
    agent.options = SkillerOptions(
        wheel=wheel,
        profile=tmp_path / "profile.json",
        providers=tmp_path / "providers.json",
    )
    agent.exec_as_root = AsyncMock()
    agent.exec_as_agent = AsyncMock(return_value=SimpleNamespace(return_code=0))
    environment = SimpleNamespace(upload_file=AsyncMock())

    asyncio.run(agent.install(environment))

    command = agent.exec_as_agent.await_args.kwargs["command"]
    install = shlex.split(command.split(" && ", 1)[1])
    assert install == [
        "env", "-u", "PIP_INDEX_URL", "-u", "PIP_EXTRA_INDEX_URL",
        "-u", "PIP_NO_INDEX", "-u", "PIP_FIND_LINKS",
        "PIP_CONFIG_FILE=/dev/null",
        "/installed-agent/skiller/venv/bin/pip", "install",
        "--index-url", "https://pypi.org/simple",
        "/installed-agent/skiller.whl",
    ]
    environment.upload_file.assert_awaited_once_with(
        wheel, "/installed-agent/skiller.whl"
    )
