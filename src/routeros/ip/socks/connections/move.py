"""RouterOS CLI command ``/ip/socks/connections/move``.

Built-in ``move`` verb for menu ``/ip/socks/connections``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ip/socks/connections/move'
__all__ = ['move']


def move(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ip/socks/connections/move``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
