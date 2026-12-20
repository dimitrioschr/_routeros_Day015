"""RouterOS CLI command ``/ip/proxy/lookups/export``.

Built-in ``export`` verb for menu ``/ip/proxy/lookups``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ip/proxy/lookups/export'
__all__ = ['export']


def export(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ip/proxy/lookups/export``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
