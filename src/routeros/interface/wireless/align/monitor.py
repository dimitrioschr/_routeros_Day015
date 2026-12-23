"""RouterOS CLI command ``/interface/wireless/align/monitor``.

RouterOS command reference for /interface/wireless/align/monitor.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/wireless/align/monitor'
__all__ = ['monitor']


@_command(__routeros_path__)
def monitor(*args: _Any, interface: _Any = None, address: _Any = None, ssid: _Any = None, rxq: _Any = None, avg_rxq: _Any = None, last_rx: _Any = None, txq: _Any = None, last_tx: _Any = None, correct: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/wireless/align/monitor``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, interface=interface, address=address, ssid=ssid, rxq=rxq, avg_rxq=avg_rxq, last_rx=last_rx, txq=txq, last_tx=last_tx, correct=correct, **kwargs)
