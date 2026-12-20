"""RouterOS CLI command ``/ipv6/dhcp-server/binding/make-static``.

Converts a dynamic binding into a static binding, so the client keeps its prefix or address.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ipv6/dhcp-server/binding/make-static'
__all__ = ['make_static']


def make_static(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ipv6/dhcp-server/binding/make-static``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
