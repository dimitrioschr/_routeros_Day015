"""RouterOS CLI command ``/tool/romon/ping``.

Ping a router over the RoMON overlay by its RoMON ID, without any IP connectivity.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'tool/romon/ping'
__all__ = ['ping']


def ping(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/tool/romon/ping``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
