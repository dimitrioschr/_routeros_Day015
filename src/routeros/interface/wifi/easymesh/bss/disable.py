"""RouterOS CLI command ``/interface/wifi/easymesh/bss/disable``.

Built-in ``disable`` verb for menu ``/interface/wifi/easymesh/bss``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/wifi/easymesh/bss/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, almac: _Any = None, radio_mac: _Any = None, bssid: _Any = None, ssid: _Any = None, fronthaul: _Any = None, backhaul: _Any = None, utilization: _Any = None, branch_utilization: _Any = None, sta_count: _Any = None, opclass: _Any = None, primary_chan: _Any = None, ieee_chan: _Any = None, width: _Any = None, uptime: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/wifi/easymesh/bss/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, almac=almac, radio_mac=radio_mac, bssid=bssid, ssid=ssid, fronthaul=fronthaul, backhaul=backhaul, utilization=utilization, branch_utilization=branch_utilization, sta_count=sta_count, opclass=opclass, primary_chan=primary_chan, ieee_chan=ieee_chan, width=width, uptime=uptime, **kwargs)
