"""RouterOS CLI command ``/lcd/interface/set``.

Built-in ``set`` verb for menu ``/lcd/interface``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'lcd/interface/set'
__all__ = ['set']


def set(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/lcd/interface/set``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
