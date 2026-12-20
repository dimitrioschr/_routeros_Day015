"""RouterOS CLI command ``/ip/proxy/direct/disable``.

Built-in ``disable`` verb for menu ``/ip/proxy/direct``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ip/proxy/direct/disable'
__all__ = ['disable']


def disable(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ip/proxy/direct/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
