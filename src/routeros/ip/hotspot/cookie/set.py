"""RouterOS CLI command ``/ip/hotspot/cookie/set``.

Built-in ``set`` verb for menu ``/ip/hotspot/cookie``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ip/hotspot/cookie/set'
__all__ = ['set']


def set(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ip/hotspot/cookie/set``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
