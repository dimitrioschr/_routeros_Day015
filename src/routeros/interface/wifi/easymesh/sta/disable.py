"""RouterOS CLI command ``/interface/wifi/easymesh/sta/disable``.

Built-in ``disable`` verb for menu ``/interface/wifi/easymesh/sta``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/wifi/easymesh/sta/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, almac: _Any = None, bssid: _Any = None, ssid: _Any = None, mac_address: _Any = None, uptime: _Any = None, last_activity: _Any = None, signal: _Any = None, backhaul: _Any = None, tx_rate: _Any = None, rx_rate: _Any = None, tx_bits_per_second: _Any = None, rx_bits_per_second: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/wifi/easymesh/sta/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, almac=almac, bssid=bssid, ssid=ssid, mac_address=mac_address, uptime=uptime, last_activity=last_activity, signal=signal, backhaul=backhaul, tx_rate=tx_rate, rx_rate=rx_rate, tx_bits_per_second=tx_bits_per_second, rx_bits_per_second=rx_bits_per_second, **kwargs)
