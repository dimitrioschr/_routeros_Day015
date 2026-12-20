"""RouterOS CLI command ``/ipv6/dhcp-server/binding/send-reconfigure``.

Sends a Reconfigure message to the client of the binding, which makes the client renew immediately. Requires use-reconfigure=yes on the server and a client that accepts Reconfigure messages, for example a RouterOS...
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ipv6/dhcp-server/binding/send-reconfigure'
__all__ = ['send_reconfigure']


def send_reconfigure(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ipv6/dhcp-server/binding/send-reconfigure``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
