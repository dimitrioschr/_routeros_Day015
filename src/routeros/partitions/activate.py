"""RouterOS CLI command ``/partitions/activate``.

RouterOS command reference for /partitions/activate.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'partitions/activate'
__all__ = ['activate']


def activate(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/partitions/activate``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
