"""RouterOS CLI command ``/ip/proxy/cache-contents/move``.

Built-in ``move`` verb for menu ``/ip/proxy/cache-contents``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ip/proxy/cache-contents/move'
__all__ = ['move']


def move(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ip/proxy/cache-contents/move``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
