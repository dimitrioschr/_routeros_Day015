"""RouterOS CLI command ``/ip/proxy/clear-cache``.

Deletes all objects from the cache of the web proxy. Changing any setting in /ip/proxy also clears the cache. For an overview of caching, see Web Proxy.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ip/proxy/clear-cache'
__all__ = ['clear_cache']


def clear_cache(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ip/proxy/clear-cache``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
