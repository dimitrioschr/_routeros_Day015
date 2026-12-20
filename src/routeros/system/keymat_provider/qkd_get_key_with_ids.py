"""RouterOS CLI command ``/system/keymat-provider/qkd-get-key-with-ids``.

RouterOS command reference for /system/keymat-provider/qkd-get-key-with-ids.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'system/keymat-provider/qkd-get-key-with-ids'
__all__ = ['qkd_get_key_with_ids']


def qkd_get_key_with_ids(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/system/keymat-provider/qkd-get-key-with-ids``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
