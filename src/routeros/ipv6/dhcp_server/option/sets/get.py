"""RouterOS CLI command ``/ipv6/dhcp-server/option/sets/get``.

Built-in ``get`` verb for menu ``/ipv6/dhcp-server/option/sets``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ipv6/dhcp-server/option/sets/get'
__all__ = ['get']


def get(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ipv6/dhcp-server/option/sets/get``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
