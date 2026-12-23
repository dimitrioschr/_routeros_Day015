"""RouterOS CLI command ``/interface/bridge/nat/reset-counters-all``.

RouterOS command reference for /interface/bridge/nat/reset-counters-all.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/bridge/nat/reset-counters-all'
__all__ = ['reset_counters_all']


@_command(__routeros_path__)
def reset_counters_all(*args: _Any, all: _Any = None, static: _Any = None, dynamic: _Any = None, chain: _Any = None, action: _Any = None, jump_target: _Any = None, new_packet_mark: _Any = None, to_src_mac_address: _Any = None, to_dst_mac_address: _Any = None, to_arp_reply_mac_address: _Any = None, new_priority: _Any = None, passthrough: _Any = None, in_interface: _Any = None, in_bridge: _Any = None, out_interface: _Any = None, out_bridge: _Any = None, in_interface_list: _Any = None, out_interface_list: _Any = None, in_bridge_list: _Any = None, out_bridge_list: _Any = None, src_mac_address: _Any = None, dst_mac_address: _Any = None, mac_protocol: _Any = None, src_address: _Any = None, dst_address: _Any = None, src_address6: _Any = None, dst_address6: _Any = None, src_port: _Any = None, dst_port: _Any = None, ip_protocol: _Any = None, packet_mark: _Any = None, packet_type: _Any = None, limit: _Any = None, _802_3_sap: _Any = None, _802_3_type: _Any = None, arp_opcode: _Any = None, arp_hardware_type: _Any = None, arp_packet_type: _Any = None, arp_src_address: _Any = None, arp_dst_address: _Any = None, arp_src_mac_address: _Any = None, arp_dst_mac_address: _Any = None, arp_gratuitous: _Any = None, vlan_id: _Any = None, vlan_priority: _Any = None, vlan_encap: _Any = None, stp_type: _Any = None, stp_flags: _Any = None, stp_root_priority: _Any = None, stp_root_address: _Any = None, stp_root_cost: _Any = None, stp_sender_priority: _Any = None, stp_sender_address: _Any = None, stp_port: _Any = None, stp_msg_age: _Any = None, stp_max_age: _Any = None, stp_hello_time: _Any = None, stp_forward_delay: _Any = None, ingress_priority: _Any = None, tls_host: _Any = None, log: _Any = None, log_prefix: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/bridge/nat/reset-counters-all``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, all=all, static=static, dynamic=dynamic, chain=chain, action=action, jump_target=jump_target, new_packet_mark=new_packet_mark, to_src_mac_address=to_src_mac_address, to_dst_mac_address=to_dst_mac_address, to_arp_reply_mac_address=to_arp_reply_mac_address, new_priority=new_priority, passthrough=passthrough, in_interface=in_interface, in_bridge=in_bridge, out_interface=out_interface, out_bridge=out_bridge, in_interface_list=in_interface_list, out_interface_list=out_interface_list, in_bridge_list=in_bridge_list, out_bridge_list=out_bridge_list, src_mac_address=src_mac_address, dst_mac_address=dst_mac_address, mac_protocol=mac_protocol, src_address=src_address, dst_address=dst_address, src_address6=src_address6, dst_address6=dst_address6, src_port=src_port, dst_port=dst_port, ip_protocol=ip_protocol, packet_mark=packet_mark, packet_type=packet_type, limit=limit, _802_3_sap=_802_3_sap, _802_3_type=_802_3_type, arp_opcode=arp_opcode, arp_hardware_type=arp_hardware_type, arp_packet_type=arp_packet_type, arp_src_address=arp_src_address, arp_dst_address=arp_dst_address, arp_src_mac_address=arp_src_mac_address, arp_dst_mac_address=arp_dst_mac_address, arp_gratuitous=arp_gratuitous, vlan_id=vlan_id, vlan_priority=vlan_priority, vlan_encap=vlan_encap, stp_type=stp_type, stp_flags=stp_flags, stp_root_priority=stp_root_priority, stp_root_address=stp_root_address, stp_root_cost=stp_root_cost, stp_sender_priority=stp_sender_priority, stp_sender_address=stp_sender_address, stp_port=stp_port, stp_msg_age=stp_msg_age, stp_max_age=stp_max_age, stp_hello_time=stp_hello_time, stp_forward_delay=stp_forward_delay, ingress_priority=ingress_priority, tls_host=tls_host, log=log, log_prefix=log_prefix, **kwargs)
