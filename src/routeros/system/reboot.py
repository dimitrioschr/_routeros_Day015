"""RouterOS CLI command ``/system/reboot``.

RouterOS command reference for /system/reboot.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'system/reboot'
__all__ = ['reboot']


def reboot(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/system/reboot``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
