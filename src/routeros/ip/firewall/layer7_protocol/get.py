"""RouterOS CLI command ``/ip/firewall/layer7-protocol/get``.

Built-in ``get`` verb for menu ``/ip/firewall/layer7-protocol``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ip/firewall/layer7-protocol/get'
__all__ = ['get']


def get(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ip/firewall/layer7-protocol/get``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
