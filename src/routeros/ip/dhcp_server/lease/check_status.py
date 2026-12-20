"""RouterOS CLI command ``/ip/dhcp-server/lease/check-status``.

Checks a lease that is in the conflict or declined status again, and frees the address when no other host answers for it any more.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ip/dhcp-server/lease/check-status'
__all__ = ['check_status']


def check_status(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ip/dhcp-server/lease/check-status``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
