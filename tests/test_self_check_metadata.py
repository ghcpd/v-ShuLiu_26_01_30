import importlib.metadata as importlib_metadata
import inspect
import pathlib
import sys

import mini_version_app.versioning as versioning

try:  # Python 3.11+
    import tomllib  # type: ignore[attr-defined]
except ImportError:  # pragma: no cover - for older Python
    import tomli as tomllib  # type: ignore


def test_versioning_uses_importlib_metadata_version(monkeypatch):
    called = {}

    def fake_version(name: str) -> str:  # pragma: no cover - stub
        called["name"] = name
        return "9.9.9"

    monkeypatch.setattr(importlib_metadata, "version", fake_version)

    assert versioning.get_version("mini-version-app") == "9.9.9"
    assert called["name"] == "mini-version-app"


def test_missing_distribution_returns_default(monkeypatch):
    def fake_version(name: str) -> str:  # pragma: no cover - stub
        raise importlib_metadata.PackageNotFoundError(name)

    monkeypatch.setattr(importlib_metadata, "version", fake_version)

    assert versioning.get_version("non-existent") == "0.0.0"


def test_source_mentions_importlib_metadata_and_not_pkg_resources():
    source = inspect.getsource(versioning)
    assert "importlib.metadata" in source
    assert "pkg_resources" not in source


def test_pyproject_has_no_runtime_setuptools_dependency():
    pyproject_path = pathlib.Path(__file__).resolve().parents[1] / "pyproject.toml"
    data = tomllib.loads(pyproject_path.read_text())

    project_deps = data.get("project", {}).get("dependencies", [])
    assert "setuptools" not in project_deps

    # Ensure build-system still uses setuptools, but this is build-time only
    build_requires = data.get("build-system", {}).get("requires", [])
    assert any("setuptools" in req for req in build_requires)
