"""RouterOS CLI command ``/ppp/profile/disable``.

Built-in ``disable`` verb for menu ``/ppp/profile``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ppp/profile/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, name: _Any = None, local_address: _Any = None, remote_address: _Any = None, remote_ipv6_prefix_pool: _Any = None, remote_ipv6_prefix_reuse: _Any = None, dhcpv6_pd_pool: _Any = None, dhcpv6_use_radius: _Any = None, dhcpv6_lease_time: _Any = None, bridge: _Any = None, bridge_port_priority: _Any = None, bridge_path_cost: _Any = None, bridge_horizon: _Any = None, bridge_learning: _Any = None, bridge_port_vid: _Any = None, bridge_port_trusted: _Any = None, session_timeout: _Any = None, idle_timeout: _Any = None, use_ipv6: _Any = None, use_mpls: _Any = None, use_compression: _Any = None, use_encryption: _Any = None, only_one: _Any = None, change_tcp_mss: _Any = None, use_upnp: _Any = None, rate_limit: _Any = None, insert_queue_before: _Any = None, parent_queue: _Any = None, queue_type: _Any = None, incoming_filter: _Any = None, outgoing_filter: _Any = None, address_list: _Any = None, interface_list: _Any = None, dns_server: _Any = None, wins_server: _Any = None, on_up: _Any = None, on_down: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ppp/profile/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, local_address=local_address, remote_address=remote_address, remote_ipv6_prefix_pool=remote_ipv6_prefix_pool, remote_ipv6_prefix_reuse=remote_ipv6_prefix_reuse, dhcpv6_pd_pool=dhcpv6_pd_pool, dhcpv6_use_radius=dhcpv6_use_radius, dhcpv6_lease_time=dhcpv6_lease_time, bridge=bridge, bridge_port_priority=bridge_port_priority, bridge_path_cost=bridge_path_cost, bridge_horizon=bridge_horizon, bridge_learning=bridge_learning, bridge_port_vid=bridge_port_vid, bridge_port_trusted=bridge_port_trusted, session_timeout=session_timeout, idle_timeout=idle_timeout, use_ipv6=use_ipv6, use_mpls=use_mpls, use_compression=use_compression, use_encryption=use_encryption, only_one=only_one, change_tcp_mss=change_tcp_mss, use_upnp=use_upnp, rate_limit=rate_limit, insert_queue_before=insert_queue_before, parent_queue=parent_queue, queue_type=queue_type, incoming_filter=incoming_filter, outgoing_filter=outgoing_filter, address_list=address_list, interface_list=interface_list, dns_server=dns_server, wins_server=wins_server, on_up=on_up, on_down=on_down, **kwargs)
