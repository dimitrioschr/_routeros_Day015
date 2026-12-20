"""RouterOS CLI command ``/ip/firewall/address-list/reset``.

Built-in ``reset`` verb for menu ``/ip/firewall/address-list``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ip/firewall/address-list/reset'
__all__ = ['reset']


def reset(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ip/firewall/address-list/reset``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
