"""RouterOS CLI command ``/cmr/device/wifi-logs``.

WiFi log monitor for the selected devices. Press c to switch to the clients view and l to return to the log entries.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'cmr/device/wifi-logs'
__all__ = ['wifi_logs']


@_command(__routeros_path__)
def wifi_logs(*args: _Any, labels: _Any = None, address: _Any = None, bssid: _Any = None, time: _Any = None, time_start: _Any = None, time_end: _Any = None, event: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/cmr/device/wifi-logs``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, labels=labels, address=address, bssid=bssid, time=time, time_start=time_start, time_end=time_end, event=event, **kwargs)
