# mini-version-app

Small example package that exposes `mini_version_app.get_version()` and a module-level `mini_version_app.__version__`. It looks up the installed distribution version via `importlib.metadata` and returns `"0.0.0"` when the distribution is not available.

## Setup

Create and activate a virtual environment:

```bash
python -m venv .venv
# PowerShell
.venv\Scripts\Activate.ps1
```

Install runtime and development dependencies in editable mode:

```bash
pip install -e .[dev]
```

## Tests

Run the test suite:

```bash
pytest
```
