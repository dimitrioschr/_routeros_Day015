"""RouterOS CLI command ``/ip/settings/disable``.

Built-in ``disable`` verb for menu ``/ip/settings``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/settings/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, ip_forward: _Any = None, send_redirects: _Any = None, accept_source_route: _Any = None, accept_redirects: _Any = None, secure_redirects: _Any = None, rp_filter: _Any = None, ipv4_multipath_hash_policy: _Any = None, tcp_syncookies: _Any = None, tcp_timestamps: _Any = None, max_neighbor_entries: _Any = None, arp_timeout: _Any = None, icmp_rate_limit: _Any = None, icmp_rate_mask: _Any = None, icmp_errors_use_inbound_interface_address: _Any = None, ipv4_high_fragment_thresh: _Any = None, ipv4_fragment_time: _Any = None, allow_fast_path: _Any = None, ipv4_fast_path_active: _Any = None, ipv4_fast_path_packets: _Any = None, ipv4_fast_path_bytes: _Any = None, ipv4_fasttrack_active: _Any = None, ipv4_fasttrack_packets: _Any = None, ipv4_fasttrack_bytes: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/settings/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, ip_forward=ip_forward, send_redirects=send_redirects, accept_source_route=accept_source_route, accept_redirects=accept_redirects, secure_redirects=secure_redirects, rp_filter=rp_filter, ipv4_multipath_hash_policy=ipv4_multipath_hash_policy, tcp_syncookies=tcp_syncookies, tcp_timestamps=tcp_timestamps, max_neighbor_entries=max_neighbor_entries, arp_timeout=arp_timeout, icmp_rate_limit=icmp_rate_limit, icmp_rate_mask=icmp_rate_mask, icmp_errors_use_inbound_interface_address=icmp_errors_use_inbound_interface_address, ipv4_high_fragment_thresh=ipv4_high_fragment_thresh, ipv4_fragment_time=ipv4_fragment_time, allow_fast_path=allow_fast_path, ipv4_fast_path_active=ipv4_fast_path_active, ipv4_fast_path_packets=ipv4_fast_path_packets, ipv4_fast_path_bytes=ipv4_fast_path_bytes, ipv4_fasttrack_active=ipv4_fasttrack_active, ipv4_fasttrack_packets=ipv4_fasttrack_packets, ipv4_fasttrack_bytes=ipv4_fasttrack_bytes, **kwargs)
