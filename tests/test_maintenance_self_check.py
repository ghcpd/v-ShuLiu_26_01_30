"""Self-check tests for the maintenance task.

These tests verify the key success criteria for the migration from
pkg_resources to importlib.metadata. They are designed to fail in
the initial baseline state and pass only after the maintenance changes.
"""
from __future__ import annotations

import ast
import inspect
from pathlib import Path

import mini_version_app.versioning as versioning
from mini_version_app import get_version


class TestImportlibMetadataImplementation:
    """Tests verifying importlib.metadata is used for version lookup."""

    def test_versioning_imports_from_importlib_metadata(self):
        """Verify that versioning.py imports from importlib.metadata."""
        source = inspect.getsource(versioning)
        # Check that importlib.metadata is imported
        assert "importlib.metadata" in source or "from importlib.metadata" in source

    def test_versioning_uses_packagenotfounderror(self):
        """Verify that PackageNotFoundError is used for missing packages."""
        source = inspect.getsource(versioning)
        assert "PackageNotFoundError" in source


class TestNoPkgResourcesDependency:
    """Tests verifying pkg_resources is no longer used."""

    def test_source_does_not_contain_pkg_resources(self):
        """Verify the module source does not contain 'pkg_resources'."""
        source = inspect.getsource(versioning)
        assert "pkg_resources" not in source

    def test_pyproject_no_setuptools_runtime_dependency(self):
        """Verify pyproject.toml does not list setuptools as a runtime dependency."""
        pyproject_path = Path(__file__).parent.parent / "pyproject.toml"
        content = pyproject_path.read_text(encoding="utf-8")

        # Parse the dependencies section manually
        in_dependencies = False
        dependencies_lines = []
        for line in content.split("\n"):
            if line.strip().startswith("dependencies"):
                in_dependencies = True
            elif in_dependencies:
                if line.strip().startswith("["):
                    break
                dependencies_lines.append(line)

        dependencies_text = "\n".join(dependencies_lines)
        # setuptools should not appear in dependencies (but may appear in build-system)
        assert "setuptools" not in dependencies_text.lower(), (
            "setuptools should not be a runtime dependency"
        )


class TestDefaultVersionBehavior:
    """Tests verifying the default version behavior for missing distributions."""

    def test_missing_distribution_returns_default(self):
        """Verify that a non-existent distribution returns '0.0.0'."""
        result = get_version("definitely-not-a-real-package-xyz-12345")
        assert result == "0.0.0"


class TestPublicAPI:
    """Tests verifying the public API is stable."""

    def test_get_version_is_callable(self):
        """Verify get_version is available and callable."""
        assert callable(get_version)

    def test_module_exposes_version(self):
        """Verify __version__ is exposed at module level."""
        import mini_version_app
        assert hasattr(mini_version_app, "__version__")
        assert isinstance(mini_version_app.__version__, str)

    def test_get_version_returns_string(self):
        """Verify get_version returns a string."""
        result = get_version("mini-version-app")
        assert isinstance(result, str)
