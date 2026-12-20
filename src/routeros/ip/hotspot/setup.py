"""RouterOS CLI command ``/ip/hotspot/setup``.

The /ip/hotspot/setup command asks the questions below and creates a HotSpot server, its server profile, the first user, and, where they are missing, the IP address, the IP pool, the DHCP server, and the masquerade...
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ip/hotspot/setup'
__all__ = ['setup']


def setup(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ip/hotspot/setup``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
