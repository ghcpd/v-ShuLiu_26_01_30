"""Self-check tests to verify the maintenance task success criteria."""

import importlib.metadata as importlib_metadata
import inspect
import tomllib
from pathlib import Path

import mini_version_app.versioning as versioning
from mini_version_app import get_version


def test_uses_importlib_metadata():
    """Verify that versioning module uses importlib.metadata."""
    source = inspect.getsource(versioning)
    assert "importlib.metadata" in source, "versioning.py should import importlib.metadata"


def test_no_pkg_resources_in_source():
    """Verify that pkg_resources is not used in the source code."""
    source = inspect.getsource(versioning)
    assert "pkg_resources" not in source, "versioning.py should not use pkg_resources"


def test_returns_default_for_missing_distribution(monkeypatch):
    """Verify that missing distributions return the default value '0.0.0'."""
    def fake_version(name: str) -> str:  # pragma: no cover
        raise importlib_metadata.PackageNotFoundError(name)

    monkeypatch.setattr(importlib_metadata, "version", fake_version)
    assert get_version("non-existent-package") == "0.0.0"


def test_no_setuptools_runtime_dependency():
    """Verify that setuptools is not listed as a runtime dependency in pyproject.toml."""
    project_root = Path(__file__).parent.parent
    pyproject_path = project_root / "pyproject.toml"
    
    # Read pyproject.toml
    with open(pyproject_path, "rb") as f:
        data = tomllib.load(f)
    
    # Check that setuptools is not in runtime dependencies
    dependencies = data.get("project", {}).get("dependencies", [])
    assert "setuptools" not in dependencies, "setuptools should not be a runtime dependency"
    
    # Verify setuptools is still in build-system requires
    build_requires = data.get("build-system", {}).get("requires", [])
    assert any("setuptools" in req for req in build_requires), "setuptools should remain in build-system"


def test_function_signature_unchanged():
    """Verify that the get_version function signature remains unchanged."""
    import inspect
    sig = inspect.signature(get_version)
    params = list(sig.parameters.keys())
    assert params == ["distribution_name"], "get_version should take 'distribution_name' parameter"
    # With __future__ annotations, return_annotation can be a string 'str' or the type str
    assert sig.return_annotation in (str, 'str', inspect.Signature.empty), \
        "get_version should return str or have no annotation"


def test_module_version_attribute_exists():
    """Verify that mini_version_app.__version__ exists and is a string."""
    import mini_version_app
    assert hasattr(mini_version_app, "__version__")
    assert isinstance(mini_version_app.__version__, str)
