"""RouterOS CLI command ``/interface/wifi/scan``.

Scans for access points and lists the ones it finds, with SSID, channel, security and signal. Takes the same parameters as frequency-scan: the interface, duration and freeze-frame-interval. See WiFi.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/wifi/scan'
__all__ = ['scan']


@_command(__routeros_path__)
def scan(*args: _Any, rounds: _Any = None, save_file: _Any = None, frequency: _Any = None, address: _Any = None, ssid: _Any = None, channel: _Any = None, security: _Any = None, signal: _Any = None, nf: _Any = None, sta_count: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/wifi/scan``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, rounds=rounds, save_file=save_file, frequency=frequency, address=address, ssid=ssid, channel=channel, security=security, signal=signal, nf=nf, sta_count=sta_count, **kwargs)
