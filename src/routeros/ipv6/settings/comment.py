"""RouterOS CLI command ``/ipv6/settings/comment``.

Built-in ``comment`` verb for menu ``/ipv6/settings``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ipv6/settings/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, disable_ipv6: _Any = None, forward: _Any = None, multipath_hash_policy: _Any = None, accept_redirects: _Any = None, accept_router_advertisements: _Any = None, accept_router_advertisements_on: _Any = None, disable_link_local_address: _Any = None, stale_neighbor_detect_interval: _Any = None, stale_neighbor_timeout: _Any = None, min_neighbor_entries: _Any = None, soft_max_neighbor_entries: _Any = None, max_neighbor_entries: _Any = None, allow_fast_path: _Any = None, ipv6_fast_path_active: _Any = None, ipv6_fast_path_packets: _Any = None, ipv6_fast_path_bytes: _Any = None, ipv6_fasttrack_active: _Any = None, ipv6_fasttrack_packets: _Any = None, ipv6_fasttrack_bytes: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ipv6/settings/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, disable_ipv6=disable_ipv6, forward=forward, multipath_hash_policy=multipath_hash_policy, accept_redirects=accept_redirects, accept_router_advertisements=accept_router_advertisements, accept_router_advertisements_on=accept_router_advertisements_on, disable_link_local_address=disable_link_local_address, stale_neighbor_detect_interval=stale_neighbor_detect_interval, stale_neighbor_timeout=stale_neighbor_timeout, min_neighbor_entries=min_neighbor_entries, soft_max_neighbor_entries=soft_max_neighbor_entries, max_neighbor_entries=max_neighbor_entries, allow_fast_path=allow_fast_path, ipv6_fast_path_active=ipv6_fast_path_active, ipv6_fast_path_packets=ipv6_fast_path_packets, ipv6_fast_path_bytes=ipv6_fast_path_bytes, ipv6_fasttrack_active=ipv6_fasttrack_active, ipv6_fasttrack_packets=ipv6_fasttrack_packets, ipv6_fasttrack_bytes=ipv6_fasttrack_bytes, **kwargs)
