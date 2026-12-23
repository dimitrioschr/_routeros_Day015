"""RouterOS CLI command ``/caps-man/interface/scan``.

RouterOS command reference for /caps-man/interface/scan.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'caps-man/interface/scan'
__all__ = ['scan']


@_command(__routeros_path__)
def scan(*args: _Any, interface: _Any = None, save_file: _Any = None, rounds: _Any = None, address: _Any = None, ssid: _Any = None, channel: _Any = None, sig: _Any = None, nf: _Any = None, snr: _Any = None, radio_name: _Any = None, routeros_version: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/caps-man/interface/scan``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, interface=interface, save_file=save_file, rounds=rounds, address=address, ssid=ssid, channel=channel, sig=sig, nf=nf, snr=snr, radio_name=radio_name, routeros_version=routeros_version, **kwargs)
