"""RouterOS CLI command ``/interface/wifi/dashboard/show-logs``.

RouterOS command reference for /interface/wifi/dashboard/show-logs.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/wifi/dashboard/show-logs'
__all__ = ['show_logs']


@_command(__routeros_path__)
def show_logs(*args: _Any, interface: _Any = None, address: _Any = None, bssid: _Any = None, time: _Any = None, time_start: _Any = None, time_end: _Any = None, event: _Any = None, signal: _Any = None, auth_type: _Any = None, tx_bytes: _Any = None, rx_bytes: _Any = None, reason: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/wifi/dashboard/show-logs``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, interface=interface, address=address, bssid=bssid, time=time, time_start=time_start, time_end=time_end, event=event, signal=signal, auth_type=auth_type, tx_bytes=tx_bytes, rx_bytes=rx_bytes, reason=reason, **kwargs)
