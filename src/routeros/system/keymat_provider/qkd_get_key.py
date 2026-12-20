"""RouterOS CLI command ``/system/keymat-provider/qkd-get-key``.

RouterOS command reference for /system/keymat-provider/qkd-get-key.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'system/keymat-provider/qkd-get-key'
__all__ = ['qkd_get_key']


def qkd_get_key(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/system/keymat-provider/qkd-get-key``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
