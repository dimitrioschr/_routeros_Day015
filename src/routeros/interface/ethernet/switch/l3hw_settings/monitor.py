"""RouterOS CLI command ``/interface/ethernet/switch/l3hw-settings/monitor``.

This command allows monitoring switch chip and L3HW related driver stats.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/ethernet/switch/l3hw-settings/monitor'
__all__ = ['monitor']


@_command(__routeros_path__)
def monitor(*args: _Any, state: _Any = None, ipv4_routes_total: _Any = None, ipv4_routes_hw: _Any = None, ipv4_routes_cpu: _Any = None, ipv4_shortest_hw_prefix: _Any = None, ipv4_hosts: _Any = None, ipv6_routes_total: _Any = None, ipv6_routes_hw: _Any = None, ipv6_routes_cpu: _Any = None, ipv6_shortest_hw_prefix: _Any = None, ipv6_hosts: _Any = None, route_queue_size: _Any = None, nexthop_cap: _Any = None, nexthop_usage: _Any = None, vxlan_mtu_packet_drop: _Any = None, fasttrack_ipv4_conns: _Any = None, fasttrack_hw_min_speed: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/ethernet/switch/l3hw-settings/monitor``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, state=state, ipv4_routes_total=ipv4_routes_total, ipv4_routes_hw=ipv4_routes_hw, ipv4_routes_cpu=ipv4_routes_cpu, ipv4_shortest_hw_prefix=ipv4_shortest_hw_prefix, ipv4_hosts=ipv4_hosts, ipv6_routes_total=ipv6_routes_total, ipv6_routes_hw=ipv6_routes_hw, ipv6_routes_cpu=ipv6_routes_cpu, ipv6_shortest_hw_prefix=ipv6_shortest_hw_prefix, ipv6_hosts=ipv6_hosts, route_queue_size=route_queue_size, nexthop_cap=nexthop_cap, nexthop_usage=nexthop_usage, vxlan_mtu_packet_drop=vxlan_mtu_packet_drop, fasttrack_ipv4_conns=fasttrack_ipv4_conns, fasttrack_hw_min_speed=fasttrack_hw_min_speed, **kwargs)
