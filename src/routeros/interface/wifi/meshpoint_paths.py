"""RouterOS CLI command ``/interface/wifi/meshpoint-paths``.

RouterOS command reference for /interface/wifi/meshpoint-paths.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/wifi/meshpoint-paths'
__all__ = ['meshpoint_paths']


def meshpoint_paths(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/wifi/meshpoint-paths``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
