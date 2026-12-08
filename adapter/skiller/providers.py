"""Resolve exact model identifiers against Skiller's provider catalog."""

import json
from pathlib import Path
from zipfile import ZipFile


def load_provider_catalog(wheel: Path, overrides: Path) -> dict:
    with ZipFile(wheel) as archive:
        catalog = json.loads(archive.read("skiller/application/config/providers.json"))
    configured = json.loads(overrides.read_text())
    for name, override in configured["providers"].items():
        catalog["providers"][name] = {**catalog["providers"].get(name, {}), **override}
    return catalog


def resolve_provider(model: str, catalog: dict) -> str:
    matches = [
        name
        for name, provider in catalog["providers"].items()
        if provider.get("enabled", True)
        and any(entry["model"] == model for entry in provider["models"])
    ]
    if not matches:
        raise ValueError(f"Model not found in enabled providers: {model}")
    if len(matches) != 1:
        raise ValueError(f"Ambiguous provider for model {model}: {', '.join(matches)}")
    return matches[0]
