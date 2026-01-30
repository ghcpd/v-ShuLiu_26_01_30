from __future__ import annotations

import inspect
from importlib import metadata as importlib_metadata

from mini_version_app import versioning


def test_missing_distribution_returns_default(monkeypatch):
    def raise_missing(_: str) -> str:  # pragma: no cover - stubbed behavior
        raise importlib_metadata.PackageNotFoundError("missing")

    monkeypatch.setattr(importlib_metadata, "version", raise_missing)

    assert versioning.get_version("missing") == "0.0.0"


def test_versioning_uses_importlib_metadata():
    source = inspect.getsource(versioning)

    assert "importlib import metadata" in source
    assert "pkg_resources" not in source
