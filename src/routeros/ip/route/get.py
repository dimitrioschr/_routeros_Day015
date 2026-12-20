"""RouterOS CLI command ``/ip/route/get``.

Built-in ``get`` verb for menu ``/ip/route``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ip/route/get'
__all__ = ['get']


def get(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ip/route/get``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
