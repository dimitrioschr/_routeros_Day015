"""RouterOS CLI command ``/routing/route/disable``.

Built-in ``disable`` verb for menu ``/routing/route``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'routing/route/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, afi: _Any = None, contribution: _Any = None, dst_address: _Any = None, routing_table: _Any = None, ve_id: _Any = None, ve_block_offset: _Any = None, ve_block_size: _Any = None, label: _Any = None, pref_src: _Any = None, gateway: _Any = None, nexthop_id: _Any = None, immediate_gw: _Any = None, check_gateway: _Any = None, distance: _Any = None, scope: _Any = None, target_scope: _Any = None, vrf_interface: _Any = None, belongs_to: _Any = None, local_address: _Any = None, route_cost: _Any = None, total_cost: _Any = None, rpki: _Any = None, rpki_aspa: _Any = None, bgp_session: _Any = None, bgp_aggregator: _Any = None, bgp_as_path: _Any = None, bgp_cluster_list: _Any = None, bgp_communities: _Any = None, bgp_ext_communities: _Any = None, bgp_large_communities: _Any = None, bgp_unknown: _Any = None, bgp_originator_id: _Any = None, bgp_nexthop: _Any = None, bgp_out_nexthop: _Any = None, bgp_weight: _Any = None, bgp_local_pref: _Any = None, bgp_igp_metric: _Any = None, bgp_pmsi: _Any = None, bgp_med: _Any = None, bgp_atomic_aggregate: _Any = None, bgp_origin: _Any = None, bgp_esi: _Any = None, bgp_otc: _Any = None, route_distinguisher: _Any = None, rip_tag: _Any = None, rip_metric: _Any = None, ospf_metric: _Any = None, ospf_tag: _Any = None, ospf_type: _Any = None, isis_type: _Any = None, isis_metric: _Any = None, mpls_labels: _Any = None, mpls_in_label: _Any = None, mpls_out_label: _Any = None, ldp_peer_id: _Any = None, ldp_label: _Any = None, mtu: _Any = None, hoplimit: _Any = None, debug_fwp_ptr: _Any = None, debug_route_ptr: _Any = None, debug_input_refs: _Any = None, debug_input_size: _Any = None, debug_input_ptr: _Any = None, debug_input_raw: _Any = None, debug_merge_refs: _Any = None, debug_merge_size: _Any = None, debug_merge_ptr: _Any = None, debug_merge_raw: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/routing/route/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, afi=afi, contribution=contribution, dst_address=dst_address, routing_table=routing_table, ve_id=ve_id, ve_block_offset=ve_block_offset, ve_block_size=ve_block_size, label=label, pref_src=pref_src, gateway=gateway, nexthop_id=nexthop_id, immediate_gw=immediate_gw, check_gateway=check_gateway, distance=distance, scope=scope, target_scope=target_scope, vrf_interface=vrf_interface, belongs_to=belongs_to, local_address=local_address, route_cost=route_cost, total_cost=total_cost, rpki=rpki, rpki_aspa=rpki_aspa, bgp_session=bgp_session, bgp_aggregator=bgp_aggregator, bgp_as_path=bgp_as_path, bgp_cluster_list=bgp_cluster_list, bgp_communities=bgp_communities, bgp_ext_communities=bgp_ext_communities, bgp_large_communities=bgp_large_communities, bgp_unknown=bgp_unknown, bgp_originator_id=bgp_originator_id, bgp_nexthop=bgp_nexthop, bgp_out_nexthop=bgp_out_nexthop, bgp_weight=bgp_weight, bgp_local_pref=bgp_local_pref, bgp_igp_metric=bgp_igp_metric, bgp_pmsi=bgp_pmsi, bgp_med=bgp_med, bgp_atomic_aggregate=bgp_atomic_aggregate, bgp_origin=bgp_origin, bgp_esi=bgp_esi, bgp_otc=bgp_otc, route_distinguisher=route_distinguisher, rip_tag=rip_tag, rip_metric=rip_metric, ospf_metric=ospf_metric, ospf_tag=ospf_tag, ospf_type=ospf_type, isis_type=isis_type, isis_metric=isis_metric, mpls_labels=mpls_labels, mpls_in_label=mpls_in_label, mpls_out_label=mpls_out_label, ldp_peer_id=ldp_peer_id, ldp_label=ldp_label, mtu=mtu, hoplimit=hoplimit, debug_fwp_ptr=debug_fwp_ptr, debug_route_ptr=debug_route_ptr, debug_input_refs=debug_input_refs, debug_input_size=debug_input_size, debug_input_ptr=debug_input_ptr, debug_input_raw=debug_input_raw, debug_merge_refs=debug_merge_refs, debug_merge_size=debug_merge_size, debug_merge_ptr=debug_merge_ptr, debug_merge_raw=debug_merge_raw, **kwargs)
