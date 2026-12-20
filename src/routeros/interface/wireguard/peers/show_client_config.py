"""RouterOS CLI command ``/interface/wireguard/peers/show-client-config``.

RouterOS command reference for /interface/wireguard/peers/show-client-config.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/wireguard/peers/show-client-config'
__all__ = ['show_client_config']


def show_client_config(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/wireguard/peers/show-client-config``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
