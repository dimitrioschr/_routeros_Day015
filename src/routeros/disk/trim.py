"""RouterOS CLI command ``/disk/trim``.

RouterOS command reference for /disk/trim.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'disk/trim'
__all__ = ['trim']


def trim(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/disk/trim``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
