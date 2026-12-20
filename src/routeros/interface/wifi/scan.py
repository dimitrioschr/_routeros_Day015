"""RouterOS CLI command ``/interface/wifi/scan``.

Scans for access points and lists the ones it finds, with SSID, channel, security and signal. Takes the same parameters as frequency-scan: the interface, duration and freeze-frame-interval. See WiFi.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/wifi/scan'
__all__ = ['scan']


def scan(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/wifi/scan``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
