"""RouterOS CLI command ``/disk/format``.

RouterOS command reference for /disk/format.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'disk/format'
__all__ = ['format']


def format(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/disk/format``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
