import importlib.metadata as importlib_metadata

from mini_version_app import get_version


def test_returns_default_when_not_installed(monkeypatch):
    def fake_version(name: str) -> str:  # pragma: no cover - simple stub
        raise importlib_metadata.PackageNotFoundError(name)

    monkeypatch.setattr(importlib_metadata, "version", fake_version)

    assert get_version("non-existent-distribution") == "0.0.0"


def test_uses_importlib_metadata_version(monkeypatch):
    called = {}

    def fake_version(name: str) -> str:  # pragma: no cover - simple stub
        called["name"] = name
        return "1.2.3"

    monkeypatch.setattr(importlib_metadata, "version", fake_version)

    assert get_version("mini-version-app") == "1.2.3"
    assert called["name"] == "mini-version-app"
