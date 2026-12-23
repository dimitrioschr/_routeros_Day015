"""RouterOS CLI command ``/interface/reset-counters``.

RouterOS command reference for /interface/reset-counters.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/reset-counters'
__all__ = ['reset_counters']


@_command(__routeros_path__)
def reset_counters(*args: _Any, name: _Any = None, mtu: _Any = None, l2mtu: _Any = None, default_name: _Any = None, type: _Any = None, actual_mtu: _Any = None, max_l2mtu: _Any = None, vrf: _Any = None, mac_address: _Any = None, last_link_down_time: _Any = None, last_link_up_time: _Any = None, link_downs: _Any = None, rx_byte: _Any = None, tx_byte: _Any = None, rx_packet: _Any = None, tx_packet: _Any = None, rx_drop: _Any = None, tx_drop: _Any = None, tx_queue_drop: _Any = None, rx_error: _Any = None, tx_error: _Any = None, fp_rx_byte: _Any = None, fp_tx_byte: _Any = None, fp_rx_packet: _Any = None, fp_tx_packet: _Any = None, fp_rps_drop: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/reset-counters``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, mtu=mtu, l2mtu=l2mtu, default_name=default_name, type=type, actual_mtu=actual_mtu, max_l2mtu=max_l2mtu, vrf=vrf, mac_address=mac_address, last_link_down_time=last_link_down_time, last_link_up_time=last_link_up_time, link_downs=link_downs, rx_byte=rx_byte, tx_byte=tx_byte, rx_packet=rx_packet, tx_packet=tx_packet, rx_drop=rx_drop, tx_drop=tx_drop, tx_queue_drop=tx_queue_drop, rx_error=rx_error, tx_error=tx_error, fp_rx_byte=fp_rx_byte, fp_tx_byte=fp_tx_byte, fp_rx_packet=fp_rx_packet, fp_tx_packet=fp_tx_packet, fp_rps_drop=fp_rps_drop, **kwargs)
