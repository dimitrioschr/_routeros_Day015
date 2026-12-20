"""RouterOS CLI command ``/ip/socks/connections/add``.

Built-in ``add`` verb for menu ``/ip/socks/connections``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ip/socks/connections/add'
__all__ = ['add']


def add(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ip/socks/connections/add``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
