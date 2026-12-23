"""RouterOS CLI command ``/interface/monitor-traffic``.

RouterOS command reference for /interface/monitor-traffic.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/monitor-traffic'
__all__ = ['monitor_traffic']


@_command(__routeros_path__)
def monitor_traffic(*args: _Any, interface: _Any = None, name: _Any = None, rx_packets_per_second: _Any = None, rx_bits_per_second: _Any = None, fp_rx_packets_per_second: _Any = None, fp_rx_bits_per_second: _Any = None, rx_drops_per_second: _Any = None, rx_errors_per_second: _Any = None, tx_packets_per_second: _Any = None, tx_bits_per_second: _Any = None, fp_tx_packets_per_second: _Any = None, fp_tx_bits_per_second: _Any = None, tx_drops_per_second: _Any = None, tx_queue_drops_per_second: _Any = None, tx_errors_per_second: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/monitor-traffic``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, interface=interface, name=name, rx_packets_per_second=rx_packets_per_second, rx_bits_per_second=rx_bits_per_second, fp_rx_packets_per_second=fp_rx_packets_per_second, fp_rx_bits_per_second=fp_rx_bits_per_second, rx_drops_per_second=rx_drops_per_second, rx_errors_per_second=rx_errors_per_second, tx_packets_per_second=tx_packets_per_second, tx_bits_per_second=tx_bits_per_second, fp_tx_packets_per_second=fp_tx_packets_per_second, fp_tx_bits_per_second=fp_tx_bits_per_second, tx_drops_per_second=tx_drops_per_second, tx_queue_drops_per_second=tx_queue_drops_per_second, tx_errors_per_second=tx_errors_per_second, **kwargs)
