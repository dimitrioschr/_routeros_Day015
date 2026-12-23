"""RouterOS CLI command ``/ip/firewall/nat/reset-counters-all``.

Sets the packet and byte counters of all rules of this table back to zero. The counters of the other firewall tables do not change. See Common Firewall Matchers and Actions.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/firewall/nat/reset-counters-all'
__all__ = ['reset_counters_all']


@_command(__routeros_path__)
def reset_counters_all(*args: _Any, all: _Any = None, static: _Any = None, dynamic: _Any = None, chain: _Any = None, action: _Any = None, jump_target: _Any = None, to_addresses: _Any = None, to_ports: _Any = None, same_not_by_dst: _Any = None, randomise_ports: _Any = None, socksify_service: _Any = None, socks5_server: _Any = None, socks5_port: _Any = None, connection_limit: _Any = None, layer7_protocol: _Any = None, realm: _Any = None, protocol: _Any = None, src_address: _Any = None, dst_address: _Any = None, fragment: _Any = None, psd: _Any = None, ipv4_options: _Any = None, src_address_type: _Any = None, dst_address_type: _Any = None, src_address_list: _Any = None, dst_address_list: _Any = None, hotspot: _Any = None, address_list: _Any = None, address_list_timeout: _Any = None, ttl: _Any = None, connection_mark: _Any = None, connection_type: _Any = None, connection_bytes: _Any = None, connection_rate: _Any = None, routing_mark: _Any = None, in_interface: _Any = None, out_interface: _Any = None, in_interface_list: _Any = None, out_interface_list: _Any = None, in_bridge_port: _Any = None, out_bridge_port: _Any = None, in_bridge_port_list: _Any = None, out_bridge_port_list: _Any = None, packet_mark: _Any = None, src_port: _Any = None, dst_port: _Any = None, port: _Any = None, icmp_options: _Any = None, src_mac_address: _Any = None, content: _Any = None, ingress_priority: _Any = None, priority: _Any = None, dscp: _Any = None, tos: _Any = None, limit: _Any = None, dst_limit: _Any = None, time: _Any = None, random: _Any = None, nth: _Any = None, tcp_mss: _Any = None, per_connection_classifier: _Any = None, packet_size: _Any = None, log: _Any = None, log_prefix: _Any = None, ipsec_policy: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/firewall/nat/reset-counters-all``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, all=all, static=static, dynamic=dynamic, chain=chain, action=action, jump_target=jump_target, to_addresses=to_addresses, to_ports=to_ports, same_not_by_dst=same_not_by_dst, randomise_ports=randomise_ports, socksify_service=socksify_service, socks5_server=socks5_server, socks5_port=socks5_port, connection_limit=connection_limit, layer7_protocol=layer7_protocol, realm=realm, protocol=protocol, src_address=src_address, dst_address=dst_address, fragment=fragment, psd=psd, ipv4_options=ipv4_options, src_address_type=src_address_type, dst_address_type=dst_address_type, src_address_list=src_address_list, dst_address_list=dst_address_list, hotspot=hotspot, address_list=address_list, address_list_timeout=address_list_timeout, ttl=ttl, connection_mark=connection_mark, connection_type=connection_type, connection_bytes=connection_bytes, connection_rate=connection_rate, routing_mark=routing_mark, in_interface=in_interface, out_interface=out_interface, in_interface_list=in_interface_list, out_interface_list=out_interface_list, in_bridge_port=in_bridge_port, out_bridge_port=out_bridge_port, in_bridge_port_list=in_bridge_port_list, out_bridge_port_list=out_bridge_port_list, packet_mark=packet_mark, src_port=src_port, dst_port=dst_port, port=port, icmp_options=icmp_options, src_mac_address=src_mac_address, content=content, ingress_priority=ingress_priority, priority=priority, dscp=dscp, tos=tos, limit=limit, dst_limit=dst_limit, time=time, random=random, nth=nth, tcp_mss=tcp_mss, per_connection_classifier=per_connection_classifier, packet_size=packet_size, log=log, log_prefix=log_prefix, ipsec_policy=ipsec_policy, **kwargs)
