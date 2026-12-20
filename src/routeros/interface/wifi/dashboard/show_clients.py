"""RouterOS CLI command ``/interface/wifi/dashboard/show-clients``.

RouterOS command reference for /interface/wifi/dashboard/show-clients.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/wifi/dashboard/show-clients'
__all__ = ['show_clients']


def show_clients(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/wifi/dashboard/show-clients``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
