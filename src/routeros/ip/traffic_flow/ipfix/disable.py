"""RouterOS CLI command ``/ip/traffic-flow/ipfix/disable``.

Built-in ``disable`` verb for menu ``/ip/traffic-flow/ipfix``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/traffic-flow/ipfix/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, nat_events: _Any = None, first_forwarded: _Any = None, last_forwarded: _Any = None, sys_init_time: _Any = None, packets: _Any = None, bytes: _Any = None, src_port: _Any = None, dst_port: _Any = None, in_interface: _Any = None, out_interface: _Any = None, protocol: _Any = None, tos: _Any = None, tcp_flags: _Any = None, dst_mac_address: _Any = None, src_mac_address: _Any = None, src_address: _Any = None, dst_address: _Any = None, src_address_mask: _Any = None, dst_address_mask: _Any = None, gateway: _Any = None, ttl: _Any = None, ip_header_length: _Any = None, is_multicast: _Any = None, ip_total_length: _Any = None, nat_src_address: _Any = None, nat_dst_address: _Any = None, nat_src_port: _Any = None, nat_dst_port: _Any = None, nat_src_address6: _Any = None, nat_dst_address6: _Any = None, ipv6_flow_label: _Any = None, udp_length: _Any = None, tcp_seq_num: _Any = None, tcp_ack_num: _Any = None, tcp_window_size: _Any = None, igmp_type: _Any = None, icmp_type: _Any = None, icmp_code: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/traffic-flow/ipfix/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, nat_events=nat_events, first_forwarded=first_forwarded, last_forwarded=last_forwarded, sys_init_time=sys_init_time, packets=packets, bytes=bytes, src_port=src_port, dst_port=dst_port, in_interface=in_interface, out_interface=out_interface, protocol=protocol, tos=tos, tcp_flags=tcp_flags, dst_mac_address=dst_mac_address, src_mac_address=src_mac_address, src_address=src_address, dst_address=dst_address, src_address_mask=src_address_mask, dst_address_mask=dst_address_mask, gateway=gateway, ttl=ttl, ip_header_length=ip_header_length, is_multicast=is_multicast, ip_total_length=ip_total_length, nat_src_address=nat_src_address, nat_dst_address=nat_dst_address, nat_src_port=nat_src_port, nat_dst_port=nat_dst_port, nat_src_address6=nat_src_address6, nat_dst_address6=nat_dst_address6, ipv6_flow_label=ipv6_flow_label, udp_length=udp_length, tcp_seq_num=tcp_seq_num, tcp_ack_num=tcp_ack_num, tcp_window_size=tcp_window_size, igmp_type=igmp_type, icmp_type=icmp_type, icmp_code=icmp_code, **kwargs)
