"""RouterOS CLI command ``/system/dashboard/show``.

RouterOS command reference for /system/dashboard/show.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'system/dashboard/show'
__all__ = ['show']


def show(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/system/dashboard/show``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
