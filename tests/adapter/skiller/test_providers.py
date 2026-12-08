import pytest

from adapter.skiller.providers import resolve_provider


def test_exact_model_resolution():
    catalog = {"providers": {"codex": {"models": [{"model": "gpt-6-luna"}]}}}
    assert resolve_provider("gpt-6-luna", catalog) == "codex"


def test_unknown_model_rejected():
    with pytest.raises(ValueError, match="not found"):
        resolve_provider("luna", {"providers": {}})


def test_ambiguous_model_rejected():
    provider = {"models": [{"model": "same"}]}
    with pytest.raises(ValueError, match="Ambiguous"):
        resolve_provider("same", {"providers": {"one": provider, "two": provider}})


def test_disabled_provider_excluded():
    catalog = {"providers": {"codex": {
        "enabled": False, "models": [{"model": "gpt-6-luna"}]
    }}}
    with pytest.raises(ValueError, match="not found"):
        resolve_provider("gpt-6-luna", catalog)


def test_partial_overrides_preserve_catalog(tmp_path):
    import json
    from zipfile import ZipFile
    from adapter.skiller.providers import load_provider_catalog
    wheel = tmp_path / "test.whl"
    with ZipFile(wheel, "w") as archive:
        archive.writestr("skiller/application/config/providers.json", json.dumps({
            "providers": {"codex": {"adapter": "codex", "models": [{"model": "model"}]}}}))
    overrides = tmp_path / "providers.json"
    overrides.write_text('{"providers":{"codex":{"credentials_file":"/secret"}}}')
    catalog = load_provider_catalog(wheel, overrides)
    assert resolve_provider("model", catalog) == "codex"
    assert catalog["providers"]["codex"]["credentials_file"] == "/secret"
