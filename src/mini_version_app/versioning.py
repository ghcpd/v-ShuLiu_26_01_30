from __future__ import annotations

import importlib.metadata as importlib_metadata


def get_version(distribution_name: str) -> str:
    """Return the installed version for *distribution_name*.

    This implementation uses :func:`importlib.metadata.version` to
    look up the installed distribution version. If the distribution
    cannot be found, it returns ``"0.0.0"`` as a safe default.
    """
    try:
        return importlib_metadata.version(distribution_name)
    except importlib_metadata.PackageNotFoundError:
        return "0.0.0"
