"""RouterOS CLI command ``/disk/eject``.

RouterOS command reference for /disk/eject.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'disk/eject'
__all__ = ['eject']


def eject(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/disk/eject``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
