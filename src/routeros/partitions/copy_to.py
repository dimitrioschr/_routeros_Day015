"""RouterOS CLI command ``/partitions/copy-to``.

RouterOS command reference for /partitions/copy-to.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'partitions/copy-to'
__all__ = ['copy_to']


def copy_to(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/partitions/copy-to``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
