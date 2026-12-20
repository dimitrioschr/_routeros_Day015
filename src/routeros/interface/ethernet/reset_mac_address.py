"""RouterOS CLI command ``/interface/ethernet/reset-mac-address``.

RouterOS command reference for /interface/ethernet/reset-mac-address.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/ethernet/reset-mac-address'
__all__ = ['reset_mac_address']


def reset_mac_address(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/ethernet/reset-mac-address``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
