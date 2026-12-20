"""RouterOS CLI command ``/interface/wifi/wps-client``.

Gets authentication information from a WPS-enabled AP and connects to it. Takes the interface as the first argument, duration (time out when no AP is found, unlimited by default) and interval (output update interval,...
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/wifi/wps-client'
__all__ = ['wps_client']


def wps_client(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/wifi/wps-client``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
