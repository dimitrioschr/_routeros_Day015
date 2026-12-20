"""RouterOS CLI command ``/ip/hotspot/profile/print``.

Built-in ``print`` verb for menu ``/ip/hotspot/profile``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ip/hotspot/profile/print'
__all__ = ['print']


def print(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ip/hotspot/profile/print``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
