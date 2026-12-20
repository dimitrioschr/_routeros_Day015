"""RouterOS CLI command ``/interface/ethernet/cable-test``.

RouterOS command reference for /interface/ethernet/cable-test.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/ethernet/cable-test'
__all__ = ['cable_test']


def cable_test(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/ethernet/cable-test``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
