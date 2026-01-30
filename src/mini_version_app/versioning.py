from __future__ import annotations

try:
    import importlib.metadata as importlib_metadata
except ImportError:  # pragma: no cover - for very old Python runtimes
    import importlib_metadata  # type: ignore


def get_version(distribution_name: str) -> str:
    """Return the installed version for *distribution_name* using distribution metadata.

    If the distribution cannot be found, return the safe default ``"0.0.0"``.
    """
    try:
        return importlib_metadata.version(distribution_name)
    except importlib_metadata.PackageNotFoundError:
        return "0.0.0"
