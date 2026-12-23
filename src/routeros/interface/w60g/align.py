"""RouterOS CLI command ``/interface/w60g/align``.

RouterOS command reference for /interface/w60g/align.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/w60g/align'
__all__ = ['align']


@_command(__routeros_path__)
def align(*args: _Any, connected: _Any = None, frequency: _Any = None, remote_address: _Any = None, tx_mcs: _Any = None, tx_phy_rate: _Any = None, signal: _Any = None, rssi: _Any = None, _10s_average_rssi: _Any = None, tx_sector: _Any = None, tx_sector_info: _Any = None, distance: _Any = None, baseband_temperature: _Any = None, rf_temperature: _Any = None, tx_packet_error_rate: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/w60g/align``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, connected=connected, frequency=frequency, remote_address=remote_address, tx_mcs=tx_mcs, tx_phy_rate=tx_phy_rate, signal=signal, rssi=rssi, _10s_average_rssi=_10s_average_rssi, tx_sector=tx_sector, tx_sector_info=tx_sector_info, distance=distance, baseband_temperature=baseband_temperature, rf_temperature=rf_temperature, tx_packet_error_rate=tx_packet_error_rate, **kwargs)
