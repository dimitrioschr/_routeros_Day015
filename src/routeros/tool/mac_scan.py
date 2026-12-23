"""RouterOS CLI command ``/tool/mac-scan``.

Lists the devices that send MikroTik Neighbor Discovery (MNDP) announcements on an interface, with their MAC address and IPv4 address, to find the MAC address for MAC Telnet or MAC WinBox. A device appears whatever...
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'tool/mac-scan'
__all__ = ['mac_scan']


@_command(__routeros_path__)
def mac_scan(*args: _Any, interface: _Any = None, mac_address: _Any = None, address: _Any = None, age: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/tool/mac-scan``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, interface=interface, mac_address=mac_address, address=address, age=age, **kwargs)
