"""RouterOS CLI command ``/ip/firewall/layer7-protocol/find``.

Built-in ``find`` verb for menu ``/ip/firewall/layer7-protocol``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ip/firewall/layer7-protocol/find'
__all__ = ['find']


def find(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ip/firewall/layer7-protocol/find``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
