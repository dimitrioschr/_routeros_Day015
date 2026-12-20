"""RouterOS CLI command ``/interface/wifi/devel``.

RouterOS command reference for /interface/wifi/devel.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/wifi/devel'
__all__ = ['devel']


def devel(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/wifi/devel``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
