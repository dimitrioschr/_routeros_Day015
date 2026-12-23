"""RouterOS CLI command ``/interface/ethernet/switch/l3hw-settings/advanced/monitor``.

An enhanced version of Monitor with extra telemetry data for advanced users. Advanced Monitor contains all data from the basic monitor as well.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/ethernet/switch/l3hw-settings/advanced/monitor'
__all__ = ['monitor']


@_command(__routeros_path__)
def monitor(*args: _Any, error_code: _Any = None, state: _Any = None, ipv4_routes_total: _Any = None, ipv4_routes_hw: _Any = None, ipv4_routes_cpu: _Any = None, ipv4_shortest_hw_prefix: _Any = None, ipv4_hosts: _Any = None, ipv6_routes_total: _Any = None, ipv6_routes_hw: _Any = None, ipv6_routes_cpu: _Any = None, ipv6_shortest_hw_prefix: _Any = None, ipv6_hosts: _Any = None, route_queue_size: _Any = None, route_queue_rate: _Any = None, route_process_rate: _Any = None, nexthop_cap: _Any = None, nexthop_usage: _Any = None, vxlan_mtu_packet_drop: _Any = None, fasttrack_ipv4_conns: _Any = None, fasttrack_queue_size: _Any = None, fasttrack_queue_rate: _Any = None, fasttrack_process_rate: _Any = None, fasttrack_hw_min_speed: _Any = None, fasttrack_hw_offloaded: _Any = None, fasttrack_hw_unloaded: _Any = None, lpm_cap: _Any = None, lpm_usage: _Any = None, lpm_bank_cap: _Any = None, lpm_bank_usage: _Any = None, pbr_cap: _Any = None, pbr_usage: _Any = None, pbr_lpm_bank: _Any = None, nat_usage: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/ethernet/switch/l3hw-settings/advanced/monitor``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, error_code=error_code, state=state, ipv4_routes_total=ipv4_routes_total, ipv4_routes_hw=ipv4_routes_hw, ipv4_routes_cpu=ipv4_routes_cpu, ipv4_shortest_hw_prefix=ipv4_shortest_hw_prefix, ipv4_hosts=ipv4_hosts, ipv6_routes_total=ipv6_routes_total, ipv6_routes_hw=ipv6_routes_hw, ipv6_routes_cpu=ipv6_routes_cpu, ipv6_shortest_hw_prefix=ipv6_shortest_hw_prefix, ipv6_hosts=ipv6_hosts, route_queue_size=route_queue_size, route_queue_rate=route_queue_rate, route_process_rate=route_process_rate, nexthop_cap=nexthop_cap, nexthop_usage=nexthop_usage, vxlan_mtu_packet_drop=vxlan_mtu_packet_drop, fasttrack_ipv4_conns=fasttrack_ipv4_conns, fasttrack_queue_size=fasttrack_queue_size, fasttrack_queue_rate=fasttrack_queue_rate, fasttrack_process_rate=fasttrack_process_rate, fasttrack_hw_min_speed=fasttrack_hw_min_speed, fasttrack_hw_offloaded=fasttrack_hw_offloaded, fasttrack_hw_unloaded=fasttrack_hw_unloaded, lpm_cap=lpm_cap, lpm_usage=lpm_usage, lpm_bank_cap=lpm_bank_cap, lpm_bank_usage=lpm_bank_usage, pbr_cap=pbr_cap, pbr_usage=pbr_usage, pbr_lpm_bank=pbr_lpm_bank, nat_usage=nat_usage, **kwargs)
