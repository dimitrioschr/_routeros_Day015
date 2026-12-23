"""RouterOS CLI command ``/interface/ethernet/switch/acl/comment``.

Built-in ``comment`` verb for menu ``/interface/ethernet/switch/acl``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/ethernet/switch/acl/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, table: _Any = None, invert_match: _Any = None, src_ports: _Any = None, dst_ports: _Any = None, service_vid: _Any = None, service_pcp: _Any = None, service_dei: _Any = None, customer_vid: _Any = None, customer_pcp: _Any = None, customer_dei: _Any = None, src_l3_port: _Any = None, dst_l3_port: _Any = None, custom_fields: _Any = None, priority: _Any = None, drop_precedence: _Any = None, dst_addr_registered: _Any = None, service_tag: _Any = None, customer_tag: _Any = None, mac_src_address: _Any = None, mac_dst_address: _Any = None, mac_protocol: _Any = None, lookup_vid: _Any = None, ip_protocol: _Any = None, fragmented: _Any = None, first_fragment: _Any = None, ttl: _Any = None, ip_dst: _Any = None, ip_src: _Any = None, dscp: _Any = None, ecn: _Any = None, ipv6_dst: _Any = None, ipv6_src: _Any = None, mac_isolation_profile: _Any = None, src_mac_addr_state: _Any = None, flow_id: _Any = None, action: _Any = None, new_dst_ports: _Any = None, new_flow_id: _Any = None, attack_filter_bypass: _Any = None, ingress_vlan_filter_bypass: _Any = None, egress_vlan_filter_bypass: _Any = None, isolation_filter_bypass: _Any = None, new_registered_state: _Any = None, src_mac_learn: _Any = None, mirror_to: _Any = None, new_service_vid: _Any = None, new_customer_vid: _Any = None, egress_vlan_translate_bypass: _Any = None, new_service_pcp: _Any = None, new_service_dei: _Any = None, new_customer_pcp: _Any = None, new_customer_dei: _Any = None, new_dscp: _Any = None, new_priority: _Any = None, new_drop_precedence: _Any = None, policer: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/ethernet/switch/acl/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, table=table, invert_match=invert_match, src_ports=src_ports, dst_ports=dst_ports, service_vid=service_vid, service_pcp=service_pcp, service_dei=service_dei, customer_vid=customer_vid, customer_pcp=customer_pcp, customer_dei=customer_dei, src_l3_port=src_l3_port, dst_l3_port=dst_l3_port, custom_fields=custom_fields, priority=priority, drop_precedence=drop_precedence, dst_addr_registered=dst_addr_registered, service_tag=service_tag, customer_tag=customer_tag, mac_src_address=mac_src_address, mac_dst_address=mac_dst_address, mac_protocol=mac_protocol, lookup_vid=lookup_vid, ip_protocol=ip_protocol, fragmented=fragmented, first_fragment=first_fragment, ttl=ttl, ip_dst=ip_dst, ip_src=ip_src, dscp=dscp, ecn=ecn, ipv6_dst=ipv6_dst, ipv6_src=ipv6_src, mac_isolation_profile=mac_isolation_profile, src_mac_addr_state=src_mac_addr_state, flow_id=flow_id, action=action, new_dst_ports=new_dst_ports, new_flow_id=new_flow_id, attack_filter_bypass=attack_filter_bypass, ingress_vlan_filter_bypass=ingress_vlan_filter_bypass, egress_vlan_filter_bypass=egress_vlan_filter_bypass, isolation_filter_bypass=isolation_filter_bypass, new_registered_state=new_registered_state, src_mac_learn=src_mac_learn, mirror_to=mirror_to, new_service_vid=new_service_vid, new_customer_vid=new_customer_vid, egress_vlan_translate_bypass=egress_vlan_translate_bypass, new_service_pcp=new_service_pcp, new_service_dei=new_service_dei, new_customer_pcp=new_customer_pcp, new_customer_dei=new_customer_dei, new_dscp=new_dscp, new_priority=new_priority, new_drop_precedence=new_drop_precedence, policer=policer, **kwargs)
