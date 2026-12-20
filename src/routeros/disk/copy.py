"""RouterOS CLI command ``/disk/copy``.

RouterOS command reference for /disk/copy.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'disk/copy'
__all__ = ['copy']


def copy(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/disk/copy``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
