import importlib.metadata as importlib_metadata
import inspect
import pathlib
import tomllib

import mini_version_app.versioning as versioning
from mini_version_app import get_version


def test_versioning_uses_importlib_metadata_and_not_pkg_resources():
    source = inspect.getsource(versioning)
    assert "importlib.metadata" in source
    assert "pkg_resources" not in source


def test_pyproject_has_no_runtime_setuptools_dependency():
    pyproject_path = pathlib.Path(__file__).resolve().parents[1] / "pyproject.toml"
    data = tomllib.loads(pyproject_path.read_text())
    deps = data.get("project", {}).get("dependencies", [])
    assert "setuptools" not in deps


def test_missing_distribution_returns_default(monkeypatch):
    def fake_version(name: str) -> str:
        raise importlib_metadata.PackageNotFoundError(name)

    monkeypatch.setattr(importlib_metadata, "version", fake_version)
    assert get_version("non-existent") == "0.0.0"


def test_get_version_calls_importlib_metadata(monkeypatch):
    called = {}

    def fake_version(name: str) -> str:
        called["name"] = name
        return "9.9.9"

    monkeypatch.setattr(importlib_metadata, "version", fake_version)

    assert get_version("mini-version-app") == "9.9.9"
    assert called["name"] == "mini-version-app"
