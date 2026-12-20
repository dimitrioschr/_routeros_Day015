"""RouterOS CLI command ``/system/health/settings/detect-fans``.

Detects the fans connected to the device, for example after installing or replacing a fan.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'system/health/settings/detect-fans'
__all__ = ['detect_fans']


def detect_fans(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/system/health/settings/detect-fans``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
