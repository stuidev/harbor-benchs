import pytest

from adapter.model_provider import resolve_provider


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
