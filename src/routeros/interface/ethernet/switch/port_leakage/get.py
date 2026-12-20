"""RouterOS CLI command ``/interface/ethernet/switch/port-leakage/get``.

Built-in ``get`` verb for menu ``/interface/ethernet/switch/port-leakage``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/ethernet/switch/port-leakage/get'
__all__ = ['get']


def get(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/ethernet/switch/port-leakage/get``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
