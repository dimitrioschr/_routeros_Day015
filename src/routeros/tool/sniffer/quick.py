"""RouterOS CLI command ``/tool/sniffer/quick``.

Shows the matching packets live, until you stop it with Q or for the time given in duration. The filter arguments are the filter- settings of /tool/sniffer without the filter- prefix, and vlan-id for filter-vlan....
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'tool/sniffer/quick'
__all__ = ['quick']


@_command(__routeros_path__)
def quick(*args: _Any, rows: _Any = None, show_frame: _Any = None, interface: _Any = None, mac_address: _Any = None, src_mac_address: _Any = None, dst_mac_address: _Any = None, mac_protocol: _Any = None, ip_protocol: _Any = None, ip_address: _Any = None, src_ip_address: _Any = None, dst_ip_address: _Any = None, ipv6_address: _Any = None, src_ipv6_address: _Any = None, dst_ipv6_address: _Any = None, port: _Any = None, src_port: _Any = None, dst_port: _Any = None, vlan_id: _Any = None, direction: _Any = None, operator_between_entries: _Any = None, cpu: _Any = None, size: _Any = None, time: _Any = None, num: _Any = None, dir: _Any = None, src_mac: _Any = None, dst_mac: _Any = None, vlan: _Any = None, src_address: _Any = None, dst_address: _Any = None, protocol: _Any = None, fp: _Any = None, raw: _Any = None, dscp: _Any = None, ecn: _Any = None, fragment_offset: _Any = None, identification: _Any = None, ip_header_size: _Any = None, ip_packet_size: _Any = None, tcp_flags: _Any = None, ttl: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/tool/sniffer/quick``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, rows=rows, show_frame=show_frame, interface=interface, mac_address=mac_address, src_mac_address=src_mac_address, dst_mac_address=dst_mac_address, mac_protocol=mac_protocol, ip_protocol=ip_protocol, ip_address=ip_address, src_ip_address=src_ip_address, dst_ip_address=dst_ip_address, ipv6_address=ipv6_address, src_ipv6_address=src_ipv6_address, dst_ipv6_address=dst_ipv6_address, port=port, src_port=src_port, dst_port=dst_port, vlan_id=vlan_id, direction=direction, operator_between_entries=operator_between_entries, cpu=cpu, size=size, time=time, num=num, dir=dir, src_mac=src_mac, dst_mac=dst_mac, vlan=vlan, src_address=src_address, dst_address=dst_address, protocol=protocol, fp=fp, raw=raw, dscp=dscp, ecn=ecn, fragment_offset=fragment_offset, identification=identification, ip_header_size=ip_header_size, ip_packet_size=ip_packet_size, tcp_flags=tcp_flags, ttl=ttl, **kwargs)
