"""RouterOS CLI command ``/ip/dhcp-server/lease/send-reconfigure``.

Sends a Reconfigure (FORCERENEW) message to the client of the lease, which makes the client renew its lease immediately. It works only for clients that got a reconfigure key, which requires use-reconfigure=yes on the...
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ip/dhcp-server/lease/send-reconfigure'
__all__ = ['send_reconfigure']


def send_reconfigure(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ip/dhcp-server/lease/send-reconfigure``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
