"""RouterOS CLI command ``/ip/dhcp-client/release``.

Releases the current lease. The client sends a DHCPRELEASE message to the DHCP server, gives up the address and starts requesting a new lease.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ip/dhcp-client/release'
__all__ = ['release']


def release(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ip/dhcp-client/release``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
