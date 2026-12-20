"""RouterOS CLI command ``/queue/tree/get``.

Built-in ``get`` verb for menu ``/queue/tree``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'queue/tree/get'
__all__ = ['get']


def get(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/queue/tree/get``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
