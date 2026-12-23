"""RouterOS CLI command ``/routing/nexthop/dump-dot``.

RouterOS command reference for /routing/nexthop/dump-dot.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'routing/nexthop/dump-dot'
__all__ = ['dump_dot']


@_command(__routeros_path__)
def dump_dot(*args: _Any, afi: _Any = None, address: _Any = None, gw_state: _Any = None, prev_reachable: _Any = None, scope: _Any = None, target_scope: _Any = None, check_gateway: _Any = None, gw_check_ok: _Any = None, interface_ok: _Any = None, bgp_vpn: _Any = None, hops: _Any = None, routes: _Any = None, immediate_gw_address: _Any = None, immediate_gw_weight: _Any = None, immediate_gw_flap_count: _Any = None, immediate_gw_interface_idx: _Any = None, immediate_gw_mpls_peer_id: _Any = None, immediate_gw_mpls_label: _Any = None, immediate_gw_blackhole: _Any = None, links: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/routing/nexthop/dump-dot``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, afi=afi, address=address, gw_state=gw_state, prev_reachable=prev_reachable, scope=scope, target_scope=target_scope, check_gateway=check_gateway, gw_check_ok=gw_check_ok, interface_ok=interface_ok, bgp_vpn=bgp_vpn, hops=hops, routes=routes, immediate_gw_address=immediate_gw_address, immediate_gw_weight=immediate_gw_weight, immediate_gw_flap_count=immediate_gw_flap_count, immediate_gw_interface_idx=immediate_gw_interface_idx, immediate_gw_mpls_peer_id=immediate_gw_mpls_peer_id, immediate_gw_mpls_label=immediate_gw_mpls_label, immediate_gw_blackhole=immediate_gw_blackhole, links=links, **kwargs)
