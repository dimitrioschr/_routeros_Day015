"""RouterOS CLI command ``/system/package/local-update/mirror/force-check``.

Check the primary local package server now and download its packages, without waiting for check-interval.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'system/package/local-update/mirror/force-check'
__all__ = ['force_check']


def force_check(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/system/package/local-update/mirror/force-check``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
