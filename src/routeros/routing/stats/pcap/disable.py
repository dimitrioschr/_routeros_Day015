"""RouterOS CLI command ``/routing/stats/pcap/disable``.

Built-in ``disable`` verb for menu ``/routing/stats/pcap``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'routing/stats/pcap/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, file: _Any = None, timestamp: _Any = None, src: _Any = None, dst: _Any = None, protocol: _Any = None, data: _Any = None, bgp_type: _Any = None, bgp_notification_code: _Any = None, bgp_notification_subcode: _Any = None, bgp_route_refresh_afi: _Any = None, bgp_route_refresh_safi: _Any = None, bgp_route_refresh_subtype: _Any = None, bgp_update_local_pref: _Any = None, bgp_update_med: _Any = None, bgp_update_nexthop: _Any = None, bgp_update_nlri: _Any = None, bgp_update_withdrawn: _Any = None, bgp_update_origin: _Any = None, bgp_update_as_path: _Any = None, bgp_update_as4_path: _Any = None, bgp_update_communities: _Any = None, bgp_update_ext_communities: _Any = None, bgp_update_large_communities: _Any = None, bgp_update_atomic_aggregate: _Any = None, bgp_update_aggregator: _Any = None, bgp_update_as4_aggregator: _Any = None, bgp_update_originator_id: _Any = None, bgp_update_cluster_list: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/routing/stats/pcap/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, file=file, timestamp=timestamp, src=src, dst=dst, protocol=protocol, data=data, bgp_type=bgp_type, bgp_notification_code=bgp_notification_code, bgp_notification_subcode=bgp_notification_subcode, bgp_route_refresh_afi=bgp_route_refresh_afi, bgp_route_refresh_safi=bgp_route_refresh_safi, bgp_route_refresh_subtype=bgp_route_refresh_subtype, bgp_update_local_pref=bgp_update_local_pref, bgp_update_med=bgp_update_med, bgp_update_nexthop=bgp_update_nexthop, bgp_update_nlri=bgp_update_nlri, bgp_update_withdrawn=bgp_update_withdrawn, bgp_update_origin=bgp_update_origin, bgp_update_as_path=bgp_update_as_path, bgp_update_as4_path=bgp_update_as4_path, bgp_update_communities=bgp_update_communities, bgp_update_ext_communities=bgp_update_ext_communities, bgp_update_large_communities=bgp_update_large_communities, bgp_update_atomic_aggregate=bgp_update_atomic_aggregate, bgp_update_aggregator=bgp_update_aggregator, bgp_update_as4_aggregator=bgp_update_as4_aggregator, bgp_update_originator_id=bgp_update_originator_id, bgp_update_cluster_list=bgp_update_cluster_list, **kwargs)
