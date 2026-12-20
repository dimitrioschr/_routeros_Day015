"""RouterOS CLI command ``/system/ups/beep``.

RouterOS command reference for /system/ups/beep.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'system/ups/beep'
__all__ = ['beep']


def beep(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/system/ups/beep``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
