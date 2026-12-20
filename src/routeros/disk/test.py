"""RouterOS CLI command ``/disk/test``.

RouterOS command reference for /disk/test.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'disk/test'
__all__ = ['test']


def test(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/disk/test``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
