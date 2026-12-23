"""RouterOS CLI command ``/ip/firewall/connection/tracking/comment``.

Built-in ``comment`` verb for menu ``/ip/firewall/connection/tracking``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/firewall/connection/tracking/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, enabled: _Any = None, tcp_syn_sent_timeout: _Any = None, tcp_syn_received_timeout: _Any = None, tcp_established_timeout: _Any = None, tcp_fin_wait_timeout: _Any = None, tcp_close_wait_timeout: _Any = None, tcp_last_ack_timeout: _Any = None, tcp_time_wait_timeout: _Any = None, tcp_close_timeout: _Any = None, tcp_max_retrans_timeout: _Any = None, tcp_unacked_timeout: _Any = None, loose_tcp_tracking: _Any = None, liberal_tcp_tracking: _Any = None, udp_timeout: _Any = None, udp_stream_timeout: _Any = None, icmp_timeout: _Any = None, generic_timeout: _Any = None, active_ipv4: _Any = None, active_ipv6: _Any = None, max_entries: _Any = None, total_entries: _Any = None, total_ip4_entries: _Any = None, total_ip6_entries: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/firewall/connection/tracking/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, enabled=enabled, tcp_syn_sent_timeout=tcp_syn_sent_timeout, tcp_syn_received_timeout=tcp_syn_received_timeout, tcp_established_timeout=tcp_established_timeout, tcp_fin_wait_timeout=tcp_fin_wait_timeout, tcp_close_wait_timeout=tcp_close_wait_timeout, tcp_last_ack_timeout=tcp_last_ack_timeout, tcp_time_wait_timeout=tcp_time_wait_timeout, tcp_close_timeout=tcp_close_timeout, tcp_max_retrans_timeout=tcp_max_retrans_timeout, tcp_unacked_timeout=tcp_unacked_timeout, loose_tcp_tracking=loose_tcp_tracking, liberal_tcp_tracking=liberal_tcp_tracking, udp_timeout=udp_timeout, udp_stream_timeout=udp_stream_timeout, icmp_timeout=icmp_timeout, generic_timeout=generic_timeout, active_ipv4=active_ipv4, active_ipv6=active_ipv6, max_entries=max_entries, total_entries=total_entries, total_ip4_entries=total_ip4_entries, total_ip6_entries=total_ip6_entries, **kwargs)
