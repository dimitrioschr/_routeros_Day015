"""RouterOS CLI command ``/ipv6/dhcp-client/renew``.

Renews the current addresses and prefixes immediately, without waiting for the renewal time. If the server does not answer, the client keeps its address and prefix while it retries.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ipv6/dhcp-client/renew'
__all__ = ['renew']


def renew(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ipv6/dhcp-client/renew``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
