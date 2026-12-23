"""RouterOS CLI command ``/tool/traffic-generator/stats/port/comment``.

Built-in ``comment`` verb for menu ``/tool/traffic-generator/stats/port``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'tool/traffic-generator/stats/port/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, seq: _Any = None, port: _Any = None, rx_unk_packet: _Any = None, rx_unk_byte: _Any = None, rx_unk_rate: _Any = None, tx_packet: _Any = None, tx_byte: _Any = None, tx_rate: _Any = None, rx_packet: _Any = None, rx_byte: _Any = None, rx_rate: _Any = None, rx_ooo: _Any = None, rx_bad_csum: _Any = None, lost_packet: _Any = None, lost_byte: _Any = None, lost_rate: _Any = None, lost_ratio: _Any = None, lat_min: _Any = None, lat_avg: _Any = None, lat_max: _Any = None, jitter: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/tool/traffic-generator/stats/port/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, seq=seq, port=port, rx_unk_packet=rx_unk_packet, rx_unk_byte=rx_unk_byte, rx_unk_rate=rx_unk_rate, tx_packet=tx_packet, tx_byte=tx_byte, tx_rate=tx_rate, rx_packet=rx_packet, rx_byte=rx_byte, rx_rate=rx_rate, rx_ooo=rx_ooo, rx_bad_csum=rx_bad_csum, lost_packet=lost_packet, lost_byte=lost_byte, lost_rate=lost_rate, lost_ratio=lost_ratio, lat_min=lat_min, lat_avg=lat_avg, lat_max=lat_max, jitter=jitter, **kwargs)
