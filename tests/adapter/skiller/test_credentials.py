import asyncio
import json

import pytest
from types import SimpleNamespace
from unittest.mock import AsyncMock

from adapter.skiller.credentials import upload_providers


def test_codex_credentials_file_upload(tmp_path, monkeypatch):
    source = tmp_path / "credentials.json"
    source.write_text('{"test_secret": "never-log-this"}')
    monkeypatch.setenv("SKILLER_OPENAI_CODEX_CREDENTIALS_FILE", str(source))
    providers = tmp_path / "providers.json"
    providers.write_text('{"providers": {"codex": {"credentials_file": "/installed-agent/skiller/secrets/openai-codex.json"}}}')
    catalog = {"providers": {"codex": {"adapter": "codex", "models": [], "credentials_file": "/installed-agent/skiller/secrets/openai-codex.json"}}}
    execute = AsyncMock(return_value=SimpleNamespace(return_code=0))
    uploads = []
    async def capture(source, target):
        uploads.append((target, source.read_text()))
    environment = SimpleNamespace(upload_file=AsyncMock(side_effect=capture))
    asyncio.run(upload_providers(environment, execute, catalog, "codex", providers, "/settings/providers.json", "/installed-agent/skiller"))
    assert uploads[0] == ("/installed-agent/skiller/secrets/openai-codex.json", source.read_text())
    effective = json.loads(uploads[1][1])
    assert effective["providers"]["codex"]["credentials_file"] == uploads[0][0]
    assert "never-log-this" not in uploads[1][1]
    assert effective["providers"]["codex"] == {"credentials_file": uploads[0][0]}
    assert uploads[1][1] == providers.read_text()
    assert execute.await_args.kwargs["command"].startswith("chmod 600")


def test_codex_requires_explicit_existing_file(tmp_path, monkeypatch):
    environment = SimpleNamespace(upload_file=AsyncMock())
    catalog = {"providers": {"codex": {"adapter": "codex"}}}
    (tmp_path / "providers.json").write_text('{"providers": {}}')
    for value in (None, "", str(tmp_path / "missing"), str(tmp_path)):
        if value is None:
            monkeypatch.delenv("SKILLER_OPENAI_CODEX_CREDENTIALS_FILE", raising=False)
        else:
            monkeypatch.setenv("SKILLER_OPENAI_CODEX_CREDENTIALS_FILE", value)
        with pytest.raises(ValueError):
            asyncio.run(upload_providers(environment, AsyncMock(), catalog, "codex", tmp_path / "providers.json", "/target", "/installed-agent/skiller"))
    environment.upload_file.assert_not_awaited()



def test_deepseek_uses_environment_without_file_transfer(tmp_path, monkeypatch):
    monkeypatch.delenv("SKILLER_OPENAI_CODEX_CREDENTIALS_FILE", raising=False)
    providers = tmp_path / "providers.json"
    providers.write_text('{"providers":{"deepseek":{"api_key_env":"SKILLER_DEEPSEEK_API_KEY"}}}')
    environment = SimpleNamespace(upload_file=AsyncMock())
    execute = AsyncMock()
    asyncio.run(upload_providers(environment, execute,
        {"providers": {"deepseek": {"adapter": "openai"}}}, "deepseek",
        providers, "/providers.json", "/installed-agent/skiller"))
    environment.upload_file.assert_awaited_once_with(providers, "/providers.json")
    execute.assert_not_awaited()


@pytest.mark.parametrize("destination", ["relative.json", "/tmp/secret", "/installed-agent/skiller/secrets/../outside", "/installed-agent/skiller/secrets"])
def test_codex_rejects_unsafe_destination(tmp_path, monkeypatch, destination):
    source = tmp_path / "credential.json"
    source.write_text("{}")
    monkeypatch.setenv("SKILLER_OPENAI_CODEX_CREDENTIALS_FILE", str(source))
    environment = SimpleNamespace(upload_file=AsyncMock())
    execute = AsyncMock()
    catalog = {"providers": {"codex": {"adapter": "codex", "credentials_file": destination}}}
    with pytest.raises(ValueError, match="sandbox secrets"):
        asyncio.run(upload_providers(environment, execute, catalog, "codex", tmp_path / "providers.json", "/target", "/installed-agent/skiller"))
    environment.upload_file.assert_not_awaited()
    execute.assert_not_awaited()
