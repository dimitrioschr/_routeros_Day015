"""RouterOS CLI command ``/ip/dhcp-client/renew``.

Renews the current lease immediately, without waiting for half of the lease time. If the server does not answer, the client continues with rebinding and keeps its address until the lease expires.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ip/dhcp-client/renew'
__all__ = ['renew']


def renew(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ip/dhcp-client/renew``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
