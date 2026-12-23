"""RouterOS CLI command ``/interface/w60g/scan``.

RouterOS command reference for /interface/w60g/scan.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/w60g/scan'
__all__ = ['scan']


@_command(__routeros_path__)
def scan(*args: _Any, address: _Any = None, ssid: _Any = None, frequency: _Any = None, signal: _Any = None, rssi: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/w60g/scan``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, address=address, ssid=ssid, frequency=frequency, signal=signal, rssi=rssi, **kwargs)
