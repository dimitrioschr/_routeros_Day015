"""RouterOS CLI command ``/tool/sniffer/start``.

Starts the sniffer with the settings in /tool/sniffer. The filter arguments are the filter- settings without the filter- prefix (interface, ip-address, port, ip-protocol), and vlan-id for filter-vlan. With filter...
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'tool/sniffer/start'
__all__ = ['start']


@_command(__routeros_path__)
def start(*args: _Any, interface: _Any = None, mac_address: _Any = None, src_mac_address: _Any = None, dst_mac_address: _Any = None, mac_protocol: _Any = None, ip_protocol: _Any = None, ip_address: _Any = None, src_ip_address: _Any = None, dst_ip_address: _Any = None, ipv6_address: _Any = None, src_ipv6_address: _Any = None, dst_ipv6_address: _Any = None, port: _Any = None, src_port: _Any = None, dst_port: _Any = None, vlan_id: _Any = None, direction: _Any = None, operator_between_entries: _Any = None, cpu: _Any = None, size: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/tool/sniffer/start``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, interface=interface, mac_address=mac_address, src_mac_address=src_mac_address, dst_mac_address=dst_mac_address, mac_protocol=mac_protocol, ip_protocol=ip_protocol, ip_address=ip_address, src_ip_address=src_ip_address, dst_ip_address=dst_ip_address, ipv6_address=ipv6_address, src_ipv6_address=src_ipv6_address, dst_ipv6_address=dst_ipv6_address, port=port, src_port=src_port, dst_port=dst_port, vlan_id=vlan_id, direction=direction, operator_between_entries=operator_between_entries, cpu=cpu, size=size, **kwargs)
