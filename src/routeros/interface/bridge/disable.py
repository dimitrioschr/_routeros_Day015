"""RouterOS CLI command ``/interface/bridge/disable``.

Built-in ``disable`` verb for menu ``/interface/bridge``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/bridge/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, name: _Any = None, mtu: _Any = None, arp: _Any = None, arp_timeout: _Any = None, protocol_mode: _Any = None, fast_forward: _Any = None, igmp_snooping: _Any = None, multicast_router: _Any = None, multicast_querier: _Any = None, querier_uses_bridge_address: _Any = None, startup_query_count: _Any = None, last_member_query_count: _Any = None, last_member_interval: _Any = None, last_member_query_interval: _Any = None, membership_interval: _Any = None, querier_interval: _Any = None, query_interval: _Any = None, query_response_interval: _Any = None, startup_query_interval: _Any = None, igmp_version: _Any = None, mld_version: _Any = None, auto_mac: _Any = None, admin_mac: _Any = None, ageing_time: _Any = None, priority: _Any = None, max_message_age: _Any = None, forward_delay: _Any = None, transmit_hold_count: _Any = None, region_name: _Any = None, region_revision: _Any = None, max_hops: _Any = None, vlan_filtering: _Any = None, ether_type: _Any = None, pvid: _Any = None, frame_types: _Any = None, ingress_filtering: _Any = None, dhcp_snooping: _Any = None, dhcp_snooping_vlan_ids: _Any = None, dhcp_agent_circuit_id: _Any = None, dhcp_agent_remote_id: _Any = None, dhcp_snooping_option82_policy: _Any = None, arp_inspection: _Any = None, dhcpv6_snooping: _Any = None, dhcpv6_agent_circuit_id: _Any = None, dhcpv6_agent_remote_id: _Any = None, ip_source_guard: _Any = None, ra_guard: _Any = None, port_cost_mode: _Any = None, mvrp: _Any = None, forward_reserved_addresses: _Any = None, max_learned_entries: _Any = None, mlag_peer_port: _Any = None, mlag_priority: _Any = None, mlag_heartbeat: _Any = None, mlag_init_delay: _Any = None, mlag_lacp_fallback: _Any = None, actual_mtu: _Any = None, l2mtu: _Any = None, mac_address: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/bridge/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, mtu=mtu, arp=arp, arp_timeout=arp_timeout, protocol_mode=protocol_mode, fast_forward=fast_forward, igmp_snooping=igmp_snooping, multicast_router=multicast_router, multicast_querier=multicast_querier, querier_uses_bridge_address=querier_uses_bridge_address, startup_query_count=startup_query_count, last_member_query_count=last_member_query_count, last_member_interval=last_member_interval, last_member_query_interval=last_member_query_interval, membership_interval=membership_interval, querier_interval=querier_interval, query_interval=query_interval, query_response_interval=query_response_interval, startup_query_interval=startup_query_interval, igmp_version=igmp_version, mld_version=mld_version, auto_mac=auto_mac, admin_mac=admin_mac, ageing_time=ageing_time, priority=priority, max_message_age=max_message_age, forward_delay=forward_delay, transmit_hold_count=transmit_hold_count, region_name=region_name, region_revision=region_revision, max_hops=max_hops, vlan_filtering=vlan_filtering, ether_type=ether_type, pvid=pvid, frame_types=frame_types, ingress_filtering=ingress_filtering, dhcp_snooping=dhcp_snooping, dhcp_snooping_vlan_ids=dhcp_snooping_vlan_ids, dhcp_agent_circuit_id=dhcp_agent_circuit_id, dhcp_agent_remote_id=dhcp_agent_remote_id, dhcp_snooping_option82_policy=dhcp_snooping_option82_policy, arp_inspection=arp_inspection, dhcpv6_snooping=dhcpv6_snooping, dhcpv6_agent_circuit_id=dhcpv6_agent_circuit_id, dhcpv6_agent_remote_id=dhcpv6_agent_remote_id, ip_source_guard=ip_source_guard, ra_guard=ra_guard, port_cost_mode=port_cost_mode, mvrp=mvrp, forward_reserved_addresses=forward_reserved_addresses, max_learned_entries=max_learned_entries, mlag_peer_port=mlag_peer_port, mlag_priority=mlag_priority, mlag_heartbeat=mlag_heartbeat, mlag_init_delay=mlag_init_delay, mlag_lacp_fallback=mlag_lacp_fallback, actual_mtu=actual_mtu, l2mtu=l2mtu, mac_address=mac_address, **kwargs)
