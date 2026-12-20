"""RouterOS CLI command ``/interface/wireguard/wg-export``.

Export the selected WireGuard interface and its peers in standard WireGuard configuration format. Select the interface with [find name=...]. The export does not include interface IP addresses, routes or firewall...
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/wireguard/wg-export'
__all__ = ['wg_export']


def wg_export(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/wireguard/wg-export``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
