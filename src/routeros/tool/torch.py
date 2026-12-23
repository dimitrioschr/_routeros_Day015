"""RouterOS CLI command ``/tool/torch``.

Shows the traffic that passes one interface right now, grouped into flows by addresses, protocol, ports and DSCP, with the rate of each flow in both directions. Torch sees packets before the firewall, and turns IP...
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'tool/torch'
__all__ = ['torch']


@_command(__routeros_path__)
def torch(*args: _Any, interface: _Any = None, src_address: _Any = None, dst_address: _Any = None, src_address6: _Any = None, dst_address6: _Any = None, mac_protocol: _Any = None, ip_protocol: _Any = None, port: _Any = None, vlan_id: _Any = None, dscp: _Any = None, cpu: _Any = None, src_port: _Any = None, dst_port: _Any = None, tx: _Any = None, rx: _Any = None, tx_packets: _Any = None, rx_packets: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/tool/torch``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, interface=interface, src_address=src_address, dst_address=dst_address, src_address6=src_address6, dst_address6=dst_address6, mac_protocol=mac_protocol, ip_protocol=ip_protocol, port=port, vlan_id=vlan_id, dscp=dscp, cpu=cpu, src_port=src_port, dst_port=dst_port, tx=tx, rx=rx, tx_packets=tx_packets, rx_packets=rx_packets, **kwargs)
