"""RouterOS CLI command ``/ip/dhcp-server/lease/make-static``.

Converts a dynamic lease into a static lease, so the client keeps its address.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ip/dhcp-server/lease/make-static'
__all__ = ['make_static']


def make_static(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ip/dhcp-server/lease/make-static``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
