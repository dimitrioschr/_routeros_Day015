"""RouterOS CLI command ``/tool/ping-speed``.

RouterOS command reference for /tool/ping-speed.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'tool/ping-speed'
__all__ = ['ping_speed']


def ping_speed(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/tool/ping-speed``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
