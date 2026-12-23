"""RouterOS CLI command ``/ip/firewall/mangle/reset-counters-all``.

Sets the packet and byte counters of all rules of this table back to zero. The counters of the other firewall tables do not change. See Common Firewall Matchers and Actions.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/firewall/mangle/reset-counters-all'
__all__ = ['reset_counters_all']


@_command(__routeros_path__)
def reset_counters_all(*args: _Any, all: _Any = None, static: _Any = None, dynamic: _Any = None, chain: _Any = None, action: _Any = None, jump_target: _Any = None, new_packet_mark: _Any = None, new_connection_mark: _Any = None, new_routing_mark: _Any = None, new_mss: _Any = None, new_dscp: _Any = None, new_priority: _Any = None, new_ttl: _Any = None, passthrough: _Any = None, tcp_flags: _Any = None, p2p: _Any = None, connection_state: _Any = None, connection_nat_state: _Any = None, sniff_target: _Any = None, sniff_target_port: _Any = None, sniff_id: _Any = None, route_dst: _Any = None, tls_host: _Any = None, connection_limit: _Any = None, layer7_protocol: _Any = None, realm: _Any = None, protocol: _Any = None, src_address: _Any = None, dst_address: _Any = None, fragment: _Any = None, psd: _Any = None, ipv4_options: _Any = None, src_address_type: _Any = None, dst_address_type: _Any = None, src_address_list: _Any = None, dst_address_list: _Any = None, hotspot: _Any = None, address_list: _Any = None, address_list_timeout: _Any = None, ttl: _Any = None, connection_mark: _Any = None, connection_type: _Any = None, connection_bytes: _Any = None, connection_rate: _Any = None, routing_mark: _Any = None, in_interface: _Any = None, out_interface: _Any = None, in_interface_list: _Any = None, out_interface_list: _Any = None, in_bridge_port: _Any = None, out_bridge_port: _Any = None, in_bridge_port_list: _Any = None, out_bridge_port_list: _Any = None, packet_mark: _Any = None, src_port: _Any = None, dst_port: _Any = None, port: _Any = None, icmp_options: _Any = None, src_mac_address: _Any = None, content: _Any = None, ingress_priority: _Any = None, priority: _Any = None, dscp: _Any = None, tos: _Any = None, limit: _Any = None, dst_limit: _Any = None, time: _Any = None, random: _Any = None, nth: _Any = None, tcp_mss: _Any = None, per_connection_classifier: _Any = None, packet_size: _Any = None, log: _Any = None, log_prefix: _Any = None, ipsec_policy: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/firewall/mangle/reset-counters-all``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, all=all, static=static, dynamic=dynamic, chain=chain, action=action, jump_target=jump_target, new_packet_mark=new_packet_mark, new_connection_mark=new_connection_mark, new_routing_mark=new_routing_mark, new_mss=new_mss, new_dscp=new_dscp, new_priority=new_priority, new_ttl=new_ttl, passthrough=passthrough, tcp_flags=tcp_flags, p2p=p2p, connection_state=connection_state, connection_nat_state=connection_nat_state, sniff_target=sniff_target, sniff_target_port=sniff_target_port, sniff_id=sniff_id, route_dst=route_dst, tls_host=tls_host, connection_limit=connection_limit, layer7_protocol=layer7_protocol, realm=realm, protocol=protocol, src_address=src_address, dst_address=dst_address, fragment=fragment, psd=psd, ipv4_options=ipv4_options, src_address_type=src_address_type, dst_address_type=dst_address_type, src_address_list=src_address_list, dst_address_list=dst_address_list, hotspot=hotspot, address_list=address_list, address_list_timeout=address_list_timeout, ttl=ttl, connection_mark=connection_mark, connection_type=connection_type, connection_bytes=connection_bytes, connection_rate=connection_rate, routing_mark=routing_mark, in_interface=in_interface, out_interface=out_interface, in_interface_list=in_interface_list, out_interface_list=out_interface_list, in_bridge_port=in_bridge_port, out_bridge_port=out_bridge_port, in_bridge_port_list=in_bridge_port_list, out_bridge_port_list=out_bridge_port_list, packet_mark=packet_mark, src_port=src_port, dst_port=dst_port, port=port, icmp_options=icmp_options, src_mac_address=src_mac_address, content=content, ingress_priority=ingress_priority, priority=priority, dscp=dscp, tos=tos, limit=limit, dst_limit=dst_limit, time=time, random=random, nth=nth, tcp_mss=tcp_mss, per_connection_classifier=per_connection_classifier, packet_size=packet_size, log=log, log_prefix=log_prefix, ipsec_policy=ipsec_policy, **kwargs)
