"""RouterOS CLI command ``/tool/traffic-generator/quick``.

RouterOS command reference for /tool/traffic-generator/quick.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'tool/traffic-generator/quick'
__all__ = ['quick']


@_command(__routeros_path__)
def quick(*args: _Any, entries_to_show: _Any = None, test_id: _Any = None, measure_out_of_order: _Any = None, cpu_core: _Any = None, stream: _Any = None, port: _Any = None, interface: _Any = None, id: _Any = None, packet_size: _Any = None, pps: _Any = None, mbps: _Any = None, tx_template: _Any = None, packet_count: _Any = None, seq: _Any = None, tx_packet: _Any = None, tx_rate: _Any = None, rx_packet: _Any = None, rx_rate: _Any = None, rx_ooo: _Any = None, rx_bad_csum: _Any = None, lost_packet: _Any = None, lost_rate: _Any = None, lost_ratio: _Any = None, lat_min: _Any = None, lat_avg: _Any = None, lat_max: _Any = None, jitter: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/tool/traffic-generator/quick``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, entries_to_show=entries_to_show, test_id=test_id, measure_out_of_order=measure_out_of_order, cpu_core=cpu_core, stream=stream, port=port, interface=interface, id=id, packet_size=packet_size, pps=pps, mbps=mbps, tx_template=tx_template, packet_count=packet_count, seq=seq, tx_packet=tx_packet, tx_rate=tx_rate, rx_packet=rx_packet, rx_rate=rx_rate, rx_ooo=rx_ooo, rx_bad_csum=rx_bad_csum, lost_packet=lost_packet, lost_rate=lost_rate, lost_ratio=lost_ratio, lat_min=lat_min, lat_avg=lat_avg, lat_max=lat_max, jitter=jitter, **kwargs)
