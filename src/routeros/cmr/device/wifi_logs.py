"""RouterOS CLI command ``/cmr/device/wifi-logs``.

WiFi log monitor for the selected devices. Press c to switch to the clients view and l to return to the log entries.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'cmr/device/wifi-logs'
__all__ = ['wifi_logs']


def wifi_logs(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/cmr/device/wifi-logs``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
