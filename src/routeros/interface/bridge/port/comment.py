"""RouterOS CLI command ``/interface/bridge/port/comment``.

Built-in ``comment`` verb for menu ``/interface/bridge/port``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/bridge/port/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, interface: _Any = None, bridge: _Any = None, priority: _Any = None, path_cost: _Any = None, internal_path_cost: _Any = None, edge: _Any = None, point_to_point: _Any = None, learn: _Any = None, horizon: _Any = None, hw: _Any = None, auto_isolate: _Any = None, restricted_role: _Any = None, restricted_tcn: _Any = None, pvid: _Any = None, frame_types: _Any = None, ingress_filtering: _Any = None, unknown_unicast_flood: _Any = None, unknown_multicast_flood: _Any = None, broadcast_flood: _Any = None, tag_stacking: _Any = None, bpdu_guard: _Any = None, trusted: _Any = None, trusted_ra: _Any = None, trusted_dhcpv6: _Any = None, trusted_arp: _Any = None, trusted_ipsg: _Any = None, mvrp_registrar_state: _Any = None, mvrp_applicant_state: _Any = None, multicast_router: _Any = None, fast_leave: _Any = None, parent: _Any = None, status: _Any = None, port_id: _Any = None, role: _Any = None, edge_port: _Any = None, edge_port_discovery: _Any = None, point_to_point_port: _Any = None, external_fdb_status: _Any = None, sending_rstp: _Any = None, learning: _Any = None, forwarding: _Any = None, actual_path_cost: _Any = None, root_path_cost: _Any = None, internal_root_path_cost: _Any = None, designated_bridge_id: _Any = None, designated_cost: _Any = None, designated_port_id: _Any = None, tx_bpdu: _Any = None, rx_bpdu: _Any = None, discard_transitions: _Any = None, forward_transitions: _Any = None, tx_tc: _Any = None, rx_tc: _Any = None, topology_changes: _Any = None, last_topology_change: _Any = None, host_moves: _Any = None, hw_offload_group: _Any = None, declared_vlan_ids: _Any = None, registered_vlan_ids: _Any = None, hw_offload: _Any = None, debug_info: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/bridge/port/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, interface=interface, bridge=bridge, priority=priority, path_cost=path_cost, internal_path_cost=internal_path_cost, edge=edge, point_to_point=point_to_point, learn=learn, horizon=horizon, hw=hw, auto_isolate=auto_isolate, restricted_role=restricted_role, restricted_tcn=restricted_tcn, pvid=pvid, frame_types=frame_types, ingress_filtering=ingress_filtering, unknown_unicast_flood=unknown_unicast_flood, unknown_multicast_flood=unknown_multicast_flood, broadcast_flood=broadcast_flood, tag_stacking=tag_stacking, bpdu_guard=bpdu_guard, trusted=trusted, trusted_ra=trusted_ra, trusted_dhcpv6=trusted_dhcpv6, trusted_arp=trusted_arp, trusted_ipsg=trusted_ipsg, mvrp_registrar_state=mvrp_registrar_state, mvrp_applicant_state=mvrp_applicant_state, multicast_router=multicast_router, fast_leave=fast_leave, parent=parent, status=status, port_id=port_id, role=role, edge_port=edge_port, edge_port_discovery=edge_port_discovery, point_to_point_port=point_to_point_port, external_fdb_status=external_fdb_status, sending_rstp=sending_rstp, learning=learning, forwarding=forwarding, actual_path_cost=actual_path_cost, root_path_cost=root_path_cost, internal_root_path_cost=internal_root_path_cost, designated_bridge_id=designated_bridge_id, designated_cost=designated_cost, designated_port_id=designated_port_id, tx_bpdu=tx_bpdu, rx_bpdu=rx_bpdu, discard_transitions=discard_transitions, forward_transitions=forward_transitions, tx_tc=tx_tc, rx_tc=rx_tc, topology_changes=topology_changes, last_topology_change=last_topology_change, host_moves=host_moves, hw_offload_group=hw_offload_group, declared_vlan_ids=declared_vlan_ids, registered_vlan_ids=registered_vlan_ids, hw_offload=hw_offload, debug_info=debug_info, **kwargs)
