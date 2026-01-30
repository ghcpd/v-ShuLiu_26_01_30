# mini-version-app

A tiny example package that exposes a helper `get_version(distribution_name: str) -> str` and module-level `__version__`. It now uses `importlib.metadata` for version lookups (no `pkg_resources` / `setuptools` at runtime). When the distribution metadata is missing, it safely returns `"0.0.0"`.

## 🔧 Setup

### 1) Create & activate a virtual environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

_or on bash/zsh:_

```bash
python -m venv .venv
source .venv/bin/activate
```

### 2) Install runtime + dev dependencies (editable)

```bash
pip install -e .[dev]
```

> ℹ️ Runtime dependencies are intentionally minimal; `setuptools` is only required for building (see `[build-system]` in `pyproject.toml`).

## ✅ Verifying the maintenance task

Run the test suite (quiet mode is configured via `pyproject.toml`):

```bash
pytest
```

Key expectations validated by tests:

- Version lookup uses `importlib.metadata.version`
- Missing distributions yield the default `"0.0.0"`
- Source code no longer references `pkg_resources`
- `setuptools` is not a runtime dependency (only build-time)

All tests should pass after the refactor.
