"""RouterOS CLI command ``/routing/bgp/vpn/move``.

Built-in ``move`` verb for menu ``/routing/bgp/vpn``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'routing/bgp/vpn/move'
__all__ = ['move']


def move(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/routing/bgp/vpn/move``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
