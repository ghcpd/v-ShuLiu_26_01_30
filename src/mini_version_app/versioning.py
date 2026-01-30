from __future__ import annotations

import importlib.metadata


def get_version(distribution_name: str) -> str:
    """Return the installed version for *distribution_name*.

    Uses :mod:`importlib.metadata` to look up the installed version.
    If the distribution cannot be found, it returns ``"0.0.0"`` as a
    safe default.
    """
    try:
        return importlib.metadata.version(distribution_name)
    except importlib.metadata.PackageNotFoundError:
        return "0.0.0"
