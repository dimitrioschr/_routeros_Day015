"""RouterOS CLI command ``/routing/bgp/vpn/set``.

Built-in ``set`` verb for menu ``/routing/bgp/vpn``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'routing/bgp/vpn/set'
__all__ = ['set']


def set(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/routing/bgp/vpn/set``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
