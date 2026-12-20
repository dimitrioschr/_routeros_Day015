"""RouterOS CLI command ``/ip/firewall/mangle/find``.

Built-in ``find`` verb for menu ``/ip/firewall/mangle``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ip/firewall/mangle/find'
__all__ = ['find']


def find(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ip/firewall/mangle/find``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
