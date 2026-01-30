# mini-version-app

A small Python package demonstrating best practices for retrieving package version metadata using `importlib.metadata`.

## Overview

This package provides a helper function `get_version(distribution_name)` that retrieves the installed version of a Python distribution and exposes its own version via `mini_version_app.__version__`.

The implementation uses Python's standard library `importlib.metadata` module (available since Python 3.8) to look up version information, avoiding unnecessary runtime dependencies on `setuptools` or `pkg_resources`.

## Features

- **Modern version lookup**: Uses `importlib.metadata.version()` for efficient version retrieval
- **Graceful fallback**: Returns `"0.0.0"` when a distribution is not found
- **Zero runtime dependencies**: No external packages required at runtime
- **Type-annotated**: Fully type-annotated API for better IDE support

## Installation

### Prerequisites

- Python 3.10 or higher

### Setting up a Virtual Environment

It is recommended to use a virtual environment for development:

**On Windows (PowerShell):**
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**On Linux/macOS:**
```bash
python -m venv .venv
source .venv/bin/activate
```

### Installing the Package

To install the package in editable mode (for development):

```bash
pip install -e .
```

To install with development dependencies (includes pytest):

```bash
pip install -e .[dev]
```

## Usage

```python
from mini_version_app import get_version, __version__

# Get the version of any installed package
version = get_version("mini-version-app")
print(version)  # e.g., "0.1.0"

# Get a package that doesn't exist
version = get_version("non-existent-package")
print(version)  # "0.0.0"

# Access this package's version directly
print(__version__)  # e.g., "0.1.0"
```

## Development

### Running Tests

The project uses `pytest` for testing. After installing with dev dependencies, run:

```bash
pytest
```

For verbose output:

```bash
pytest -v
```

For quiet mode (as configured in pyproject.toml):

```bash
pytest -q
```

### Test Coverage

The test suite includes:

- **test_no_pkg_resources.py**: Verifies that the source code doesn't use deprecated `pkg_resources`
- **test_version_behavior.py**: Tests the version lookup behavior with mocked `importlib.metadata`
- **test_self_check.py**: Comprehensive self-check tests that verify:
  - `importlib.metadata` is used for version lookup
  - No `pkg_resources` imports exist
  - Missing distributions return `"0.0.0"`
  - `setuptools` is not a runtime dependency
  - Function signatures remain stable
  - Module `__version__` attribute exists

### Project Structure

```
mini-version-app/
├── src/
│   └── mini_version_app/
│       ├── __init__.py          # Package exports and __version__
│       └── versioning.py        # Core get_version() function
├── tests/
│   ├── test_no_pkg_resources.py      # Source code validation
│   ├── test_version_behavior.py      # Behavior tests
│   └── test_self_check.py            # Comprehensive self-checks
├── pyproject.toml               # Project configuration
└── README.md                    # This file
```

## Maintenance Task Completion

This package has been successfully refactored to:

1. ✅ Use `importlib.metadata.version()` instead of `pkg_resources.get_distribution()`
2. ✅ Remove `setuptools` as a runtime dependency (remains only as a build dependency)
3. ✅ Handle missing distributions gracefully by returning `"0.0.0"`
4. ✅ Pass all existing tests without modification
5. ✅ Include comprehensive self-check tests to verify the refactor

## License

This is an example project for demonstration purposes.
