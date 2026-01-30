# mini-version-app

A small Python package that provides a helper function for retrieving the installed version of a distribution package.

## Purpose

This package exposes:

- **`get_version(distribution_name: str) -> str`**: Returns the installed version string for the given distribution name. If the distribution is not found, it returns `"0.0.0"` as a safe default.
- **`__version__`**: A module-level attribute exposing the version of `mini-version-app` itself.

The implementation uses `importlib.metadata.version` (available in Python 3.8+) for version lookups, following modern Python best practices without requiring `setuptools` at runtime.

## Installation

### Create and activate a virtual environment

```bash
# Create a virtual environment
python -m venv .venv

# Activate on Windows (PowerShell)
.venv\Scripts\Activate.ps1

# Activate on Windows (Command Prompt)
.venv\Scripts\activate.bat

# Activate on Unix/macOS
source .venv/bin/activate
```

### Install dependencies

Install the package in editable mode with development dependencies:

```bash
pip install -e .[dev]
```

This installs:
- The `mini-version-app` package in editable mode
- Development dependencies (pytest) for running tests

## Usage

```python
from mini_version_app import get_version, __version__

# Get the version of any installed package
pip_version = get_version("pip")
print(f"pip version: {pip_version}")

# Get this package's version
print(f"mini-version-app version: {__version__}")

# Returns "0.0.0" for non-existent packages
unknown = get_version("non-existent-package")
print(f"Unknown package version: {unknown}")  # "0.0.0"
```

## Running Tests

To verify everything is working correctly, run the test suite:

```bash
pytest
```

Or for more verbose output:

```bash
pytest -v
```

All tests should pass, confirming:
- Version lookup uses `importlib.metadata`
- Missing distributions return `"0.0.0"`
- No runtime dependency on `pkg_resources` or `setuptools`
- The public API works as expected

## Project Structure

```
mini-version-app/
├── pyproject.toml              # Project configuration and dependencies
├── README.md                   # This file
├── src/
│   └── mini_version_app/
│       ├── __init__.py         # Package entry point
│       └── versioning.py       # Version lookup implementation
└── tests/
    ├── test_no_pkg_resources.py      # Verifies no pkg_resources usage
    ├── test_version_behavior.py      # Tests version lookup behavior
    └── test_maintenance_self_check.py # Self-check tests for maintenance
```

## License

See the project configuration for license details.
