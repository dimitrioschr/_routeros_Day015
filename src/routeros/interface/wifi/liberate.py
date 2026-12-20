"""RouterOS CLI command ``/interface/wifi/liberate``.

RouterOS command reference for /interface/wifi/liberate.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/wifi/liberate'
__all__ = ['liberate']


def liberate(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/wifi/liberate``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
