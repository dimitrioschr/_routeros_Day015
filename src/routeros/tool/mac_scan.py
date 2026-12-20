"""RouterOS CLI command ``/tool/mac-scan``.

Lists the devices that send MikroTik Neighbor Discovery (MNDP) announcements on an interface, with their MAC address and IPv4 address, to find the MAC address for MAC Telnet or MAC WinBox. A device appears whatever...
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'tool/mac-scan'
__all__ = ['mac_scan']


def mac_scan(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/tool/mac-scan``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
