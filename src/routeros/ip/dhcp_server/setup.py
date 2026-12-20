"""RouterOS CLI command ``/ip/dhcp-server/setup``.

Interactive setup that creates an IP pool, a DHCP network and a DHCP server in one step. It asks for each value in turn, and suggests the network, gateway and address range from the address of the interface and the...
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ip/dhcp-server/setup'
__all__ = ['setup']


def setup(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ip/dhcp-server/setup``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
