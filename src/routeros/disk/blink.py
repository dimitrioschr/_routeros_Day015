"""RouterOS CLI command ``/disk/blink``.

RouterOS command reference for /disk/blink.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'disk/blink'
__all__ = ['blink']


def blink(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/disk/blink``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
