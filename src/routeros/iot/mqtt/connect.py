"""RouterOS CLI command ``/iot/mqtt/connect``.

RouterOS command reference for /iot/mqtt/connect.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'iot/mqtt/connect'
__all__ = ['connect']


def connect(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/iot/mqtt/connect``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
