"""RouterOS CLI command ``/ip/dhcp-relay/remove``.

Built-in ``remove`` verb for menu ``/ip/dhcp-relay``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ip/dhcp-relay/remove'
__all__ = ['remove']


def remove(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ip/dhcp-relay/remove``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
