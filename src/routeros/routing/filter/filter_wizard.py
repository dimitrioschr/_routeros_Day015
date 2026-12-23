"""RouterOS CLI command ``/routing/filter/filter-wizard``.

Builds a routing filter rule from parameters and adds it at the end of the chain with the comment added by filter-wizard. The command prints the rule it added, or the error, which is also logged with the route and...
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'routing/filter/filter-wizard'
__all__ = ['filter_wizard']


@_command(__routeros_path__)
def filter_wizard(*args: _Any, chain: _Any = None, dst: _Any = None, dst_len: _Any = None, gateway: _Any = None, match_chain: _Any = None, routing_table: _Any = None, afi: _Any = None, protocol: _Any = None, bgp_atomic_aggregate: _Any = None, bgp_local_origin: _Any = None, suppress_hw_offload: _Any = None, use_te_nexthop: _Any = None, blackhole: _Any = None, ospf_type: _Any = None, rpki: _Any = None, bgp_origin: _Any = None, bgp_as_path: _Any = None, bgp_communities_match: _Any = None, bgp_communities: _Any = None, bgp_communities_list_name: _Any = None, bgp_ext_communities_match: _Any = None, bgp_ext_communities: _Any = None, bgp_ext_communities_list_name: _Any = None, bgp_large_communities_match: _Any = None, bgp_large_communities: _Any = None, bgp_large_communities_list_name: _Any = None, distance: _Any = None, scope: _Any = None, scope_target: _Any = None, bgp_weight: _Any = None, bgp_local_pref: _Any = None, bgp_med: _Any = None, bgp_out_med: _Any = None, bgp_as_path_length: _Any = None, ospf_metric: _Any = None, set_distance: _Any = None, set_scope: _Any = None, set_scope_target: _Any = None, set_bgp_weight: _Any = None, set_bgp_local_pref: _Any = None, set_bgp_med: _Any = None, set_bgp_out_med: _Any = None, set_suppress_hw_offload: _Any = None, set_use_te_nexthop: _Any = None, set_blackhole: _Any = None, set_gw_check: _Any = None, set_gateway: _Any = None, set_comment: _Any = None, set_bgp_communities: _Any = None, set_bgp_communities_list: _Any = None, set_bgp_ext_communities: _Any = None, set_bgp_large_communities: _Any = None, action: _Any = None, jump_target_chain: _Any = None, rpki_verify: _Any = None, result: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/routing/filter/filter-wizard``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, chain=chain, dst=dst, dst_len=dst_len, gateway=gateway, match_chain=match_chain, routing_table=routing_table, afi=afi, protocol=protocol, bgp_atomic_aggregate=bgp_atomic_aggregate, bgp_local_origin=bgp_local_origin, suppress_hw_offload=suppress_hw_offload, use_te_nexthop=use_te_nexthop, blackhole=blackhole, ospf_type=ospf_type, rpki=rpki, bgp_origin=bgp_origin, bgp_as_path=bgp_as_path, bgp_communities_match=bgp_communities_match, bgp_communities=bgp_communities, bgp_communities_list_name=bgp_communities_list_name, bgp_ext_communities_match=bgp_ext_communities_match, bgp_ext_communities=bgp_ext_communities, bgp_ext_communities_list_name=bgp_ext_communities_list_name, bgp_large_communities_match=bgp_large_communities_match, bgp_large_communities=bgp_large_communities, bgp_large_communities_list_name=bgp_large_communities_list_name, distance=distance, scope=scope, scope_target=scope_target, bgp_weight=bgp_weight, bgp_local_pref=bgp_local_pref, bgp_med=bgp_med, bgp_out_med=bgp_out_med, bgp_as_path_length=bgp_as_path_length, ospf_metric=ospf_metric, set_distance=set_distance, set_scope=set_scope, set_scope_target=set_scope_target, set_bgp_weight=set_bgp_weight, set_bgp_local_pref=set_bgp_local_pref, set_bgp_med=set_bgp_med, set_bgp_out_med=set_bgp_out_med, set_suppress_hw_offload=set_suppress_hw_offload, set_use_te_nexthop=set_use_te_nexthop, set_blackhole=set_blackhole, set_gw_check=set_gw_check, set_gateway=set_gateway, set_comment=set_comment, set_bgp_communities=set_bgp_communities, set_bgp_communities_list=set_bgp_communities_list, set_bgp_ext_communities=set_bgp_ext_communities, set_bgp_large_communities=set_bgp_large_communities, action=action, jump_target_chain=jump_target_chain, rpki_verify=rpki_verify, result=result, **kwargs)
