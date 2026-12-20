"""RouterOS CLI command ``/interface/wireless/wps-client``.

RouterOS command reference for /interface/wireless/wps-client.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/wireless/wps-client'
__all__ = ['wps_client']


def wps_client(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/wireless/wps-client``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
