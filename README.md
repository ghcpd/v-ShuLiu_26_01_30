# mini-version-app

A minimal example package exposing `mini_version_app.get_version(distribution_name: str) -> str` and `mini_version_app.__version__` using `importlib.metadata` for version lookup. Missing distributions return the safe default `"0.0.0"`. No runtime dependency on `setuptools`.

## Setup

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

## Install

```powershell
pip install -e .[dev]
```

## Tests

```powershell
pytest -q
```

All tests should pass, including self-checks ensuring `importlib.metadata` is used, `pkg_resources` is absent, missing distributions return `"0.0.0"`, and runtime `setuptools` is not required.
