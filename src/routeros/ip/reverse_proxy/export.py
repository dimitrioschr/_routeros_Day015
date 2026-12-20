"""RouterOS CLI command ``/ip/reverse-proxy/export``.

Built-in ``export`` verb for menu ``/ip/reverse-proxy``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ip/reverse-proxy/export'
__all__ = ['export']


def export(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ip/reverse-proxy/export``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
