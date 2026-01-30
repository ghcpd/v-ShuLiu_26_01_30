# mini-version-app

A minimal Python package that exposes a helper function `mini_version_app.get_version(distribution_name: str) -> str` and a module-level `mini_version_app.__version__`. It retrieves the installed distribution version via `importlib.metadata.version` and falls back to the safe default `"0.0.0"` when the distribution metadata is not found. The package intentionally avoids any runtime dependency on `setuptools` / `pkg_resources`.

## 🔧 Setup

> Requires Python ≥ 3.10

### 1) Create & activate a virtual environment

```powershell
# from the repository root
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

_On macOS/Linux:_

```bash
python -m venv .venv
source .venv/bin/activate
```

### 2) Install the project (editable) with dev dependencies

```bash
pip install -e .[dev]
```

This installs the package in editable mode and pulls in `pytest` for tests. Runtime dependencies are empty; `setuptools` remains only a build-time requirement in `pyproject.toml`.

## ✅ Verifying the maintenance task

Run the test suite (same command before and after the refactor):

```bash
pytest
```

All tests should pass, including the self-checks that ensure:

- `mini_version_app.versioning.get_version` uses `importlib.metadata.version`
- Missing distributions return `"0.0.0"`
- Source code does **not** reference `pkg_resources`
- `setuptools` is not listed as a runtime dependency in `pyproject.toml`

## 🧩 Usage example

```python
from mini_version_app import get_version, __version__

print(get_version("mini-version-app"))  # e.g. "0.1.0" when installed
print(__version__)  # mirrors the package's installed version or "0.0.0"
```
