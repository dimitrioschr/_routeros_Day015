"""RouterOS CLI command ``/ip/packing/set``.

Built-in ``set`` verb for menu ``/ip/packing``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ip/packing/set'
__all__ = ['set']


def set(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ip/packing/set``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
