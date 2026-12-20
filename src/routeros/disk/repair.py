"""RouterOS CLI command ``/disk/repair``.

RouterOS command reference for /disk/repair.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'disk/repair'
__all__ = ['repair']


def repair(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/disk/repair``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
