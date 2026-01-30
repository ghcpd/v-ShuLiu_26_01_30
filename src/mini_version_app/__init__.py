from __future__ import annotations

from .versioning import get_version

__all__ = ["get_version", "__version__"]

_DISTRIBUTION_NAME = "mini-version-app"

__version__ = get_version(_DISTRIBUTION_NAME)
