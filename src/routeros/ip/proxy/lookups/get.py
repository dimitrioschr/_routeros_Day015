"""RouterOS CLI command ``/ip/proxy/lookups/get``.

Built-in ``get`` verb for menu ``/ip/proxy/lookups``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ip/proxy/lookups/get'
__all__ = ['get']


def get(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ip/proxy/lookups/get``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
