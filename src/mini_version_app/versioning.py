from __future__ import annotations

from importlib import metadata as importlib_metadata


def get_version(distribution_name: str) -> str:
    """Return the installed version for *distribution_name*.

    If the distribution cannot be found, return ``"0.0.0"`` as a
    safe default.
    """
    try:
        return importlib_metadata.version(distribution_name)
    except importlib_metadata.PackageNotFoundError:
        return "0.0.0"
