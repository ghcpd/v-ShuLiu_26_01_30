from __future__ import annotations

try:
    # Baseline implementation intentionally uses ``pkg_resources`` from
    # ``setuptools`` so that the maintenance task can migrate it to
    # :mod:`importlib.metadata`.
    from pkg_resources import DistributionNotFound, get_distribution  # type: ignore
except Exception:  # pragma: no cover - very defensive fallback
    get_distribution = None  # type: ignore[assignment]
    DistributionNotFound = Exception  # type: ignore[assignment]


def get_version(distribution_name: str) -> str:
    """Return the installed version for *distribution_name*.

    This *baseline* implementation uses ``pkg_resources.get_distribution``.
    If the distribution cannot be found, it returns ``"0.0.0"`` as a
    safe default.

    The maintenance task for this repo is to replace this
    implementation with one based on :mod:`importlib.metadata` so that
    ``setuptools`` is no longer required at runtime.
    """
    if get_distribution is None:
        return "0.0.0"

    try:
        dist = get_distribution(distribution_name)
    except DistributionNotFound:
        return "0.0.0"

    version = getattr(dist, "version", None)
    return "0.0.0" if version is None else str(version)
