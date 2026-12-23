"""RouterOS CLI command ``/ip/dns/comment``.

Built-in ``comment`` verb for menu ``/ip/dns``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/dns/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, servers: _Any = None, use_doh_server: _Any = None, verify_doh_cert: _Any = None, doh_max_server_connections: _Any = None, doh_max_concurrent_queries: _Any = None, doh_timeout: _Any = None, allow_remote_requests: _Any = None, max_udp_packet_size: _Any = None, query_server_timeout: _Any = None, query_total_timeout: _Any = None, max_concurrent_queries: _Any = None, max_concurrent_tcp_sessions: _Any = None, cache_size: _Any = None, cache_max_ttl: _Any = None, address_list_extra_time: _Any = None, vrf: _Any = None, mdns_repeat_ifaces: _Any = None, dynamic_servers: _Any = None, cache_used: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/dns/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, servers=servers, use_doh_server=use_doh_server, verify_doh_cert=verify_doh_cert, doh_max_server_connections=doh_max_server_connections, doh_max_concurrent_queries=doh_max_concurrent_queries, doh_timeout=doh_timeout, allow_remote_requests=allow_remote_requests, max_udp_packet_size=max_udp_packet_size, query_server_timeout=query_server_timeout, query_total_timeout=query_total_timeout, max_concurrent_queries=max_concurrent_queries, max_concurrent_tcp_sessions=max_concurrent_tcp_sessions, cache_size=cache_size, cache_max_ttl=cache_max_ttl, address_list_extra_time=address_list_extra_time, vrf=vrf, mdns_repeat_ifaces=mdns_repeat_ifaces, dynamic_servers=dynamic_servers, cache_used=cache_used, **kwargs)
