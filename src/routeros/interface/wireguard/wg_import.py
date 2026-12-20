"""RouterOS CLI command ``/interface/wireguard/wg-import``.

RouterOS command reference for /interface/wireguard/wg-import.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/wireguard/wg-import'
__all__ = ['wg_import']


def wg_import(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/wireguard/wg-import``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
