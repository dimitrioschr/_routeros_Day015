"""RouterOS CLI command ``/system/package/unschedule``.

RouterOS command reference for /system/package/unschedule.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'system/package/unschedule'
__all__ = ['unschedule']


def unschedule(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/system/package/unschedule``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
