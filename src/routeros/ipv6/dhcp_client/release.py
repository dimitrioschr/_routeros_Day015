"""RouterOS CLI command ``/ipv6/dhcp-client/release``.

Releases the current addresses and prefixes. The client sends a Release message to the server, then starts over and solicits again.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ipv6/dhcp-client/release'
__all__ = ['release']


def release(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ipv6/dhcp-client/release``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
