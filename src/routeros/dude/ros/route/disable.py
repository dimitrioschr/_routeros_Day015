"""RouterOS CLI command ``/dude/ros/route/disable``.

Built-in ``disable`` verb for menu ``/dude/ros/route``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'dude/ros/route/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, device: _Any = None, dst_address: _Any = None, pref_src: _Any = None, gateway: _Any = None, check_gateway: _Any = None, type: _Any = None, distance: _Any = None, scope: _Any = None, target_scope: _Any = None, routing_mark: _Any = None, vrf_interface: _Any = None, bgp_as_path: _Any = None, bgp_local_pref: _Any = None, bgp_prepend: _Any = None, bgp_med: _Any = None, bgp_atomic_aggregate: _Any = None, bgp_origin: _Any = None, bgp_communities: _Any = None, route_tag: _Any = None, gateway_status: _Any = None, bgp_weight: _Any = None, bgp_ext_communities: _Any = None, received_from: _Any = None, ospf_metric: _Any = None, ospf_type: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/dude/ros/route/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, device=device, dst_address=dst_address, pref_src=pref_src, gateway=gateway, check_gateway=check_gateway, type=type, distance=distance, scope=scope, target_scope=target_scope, routing_mark=routing_mark, vrf_interface=vrf_interface, bgp_as_path=bgp_as_path, bgp_local_pref=bgp_local_pref, bgp_prepend=bgp_prepend, bgp_med=bgp_med, bgp_atomic_aggregate=bgp_atomic_aggregate, bgp_origin=bgp_origin, bgp_communities=bgp_communities, route_tag=route_tag, gateway_status=gateway_status, bgp_weight=bgp_weight, bgp_ext_communities=bgp_ext_communities, received_from=received_from, ospf_metric=ospf_metric, ospf_type=ospf_type, **kwargs)
