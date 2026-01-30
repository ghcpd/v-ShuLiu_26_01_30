from __future__ import annotations

import importlib.metadata as importlib_metadata


def get_version(distribution_name: str) -> str:
    """Return the installed version for *distribution_name*.

    Uses :mod:`importlib.metadata`. Returns ``"0.0.0"`` if the
    distribution cannot be found.
    """
    try:
        return str(importlib_metadata.version(distribution_name))
    except importlib_metadata.PackageNotFoundError:
        return "0.0.0"
