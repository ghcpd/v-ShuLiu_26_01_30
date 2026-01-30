import importlib
import inspect
import re
from pathlib import Path

import mini_version_app.versioning as versioning


def _load_pyproject():
    pyproject_path = Path(__file__).resolve().parents[1] / "pyproject.toml"
    content = pyproject_path.read_text(encoding="utf-8")
    try:  # Python 3.11+
        import tomllib  # type: ignore

        return tomllib.loads(content)
    except ModuleNotFoundError:
        return content  # fall back to raw text parsing


def test_importlib_metadata_used_in_source():
    source = inspect.getsource(versioning)
    assert "importlib.metadata" in source or "importlib_metadata" in source


def test_pyproject_runtime_dependencies_exclude_setuptools():
    data = _load_pyproject()

    if isinstance(data, str):
        # minimal parsing: capture [project] block and inspect dependencies lines
        match = re.search(r"\[project\](.*?)(\n\[|\Z)", data, flags=re.S)
        assert match, "[project] section not found in pyproject.toml"
        project_block = match.group(1)
        # Look for any dependency entry mentioning setuptools
        assert "setuptools" not in project_block, "setuptools should not be a runtime dependency"
    else:
        deps = data.get("project", {}).get("dependencies", [])
        assert "setuptools" not in deps, "setuptools should not be a runtime dependency"
