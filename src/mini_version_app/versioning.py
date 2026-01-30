from __future__ import annotations

import importlib.metadata as importlib_metadata


def get_version(distribution_name: str) -> str:
    """Return the installed version for *distribution_name*.

    Uses :func:`importlib.metadata.version`. If the distribution cannot be
    found, returns the safe default string ``"0.0.0"``.
    """
    try:
        return importlib_metadata.version(distribution_name)
    except importlib_metadata.PackageNotFoundError:
        return "0.0.0"
