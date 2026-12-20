"""RouterOS CLI command ``/system/check-disk``.

RouterOS command reference for /system/check-disk.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'system/check-disk'
__all__ = ['check_disk']


def check_disk(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/system/check-disk``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
