"""RouterOS CLI command ``/tool/ping``.

Sends ICMP echo requests (IPv4) or ICMPv6 echo requests (IPv6) to a host and shows each reply with its round-trip time, TTL and status, then a summary. /ping is the short form of /tool/ping. With arp-ping or nd-ping,...
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'tool/ping'
__all__ = ['ping']


@_command(__routeros_path__)
def ping(*args: _Any, address: _Any = None, interval: _Any = None, size: _Any = None, ttl: _Any = None, dscp: _Any = None, do_not_fragment: _Any = None, src_address: _Any = None, arp_ping: _Any = None, count: _Any = None, nd_ping: _Any = None, interface: _Any = None, vrf: _Any = None, seq: _Any = None, host: _Any = None, time: _Any = None, status: _Any = None, sent: _Any = None, received: _Any = None, packet_loss: _Any = None, min_rtt: _Any = None, avg_rtt: _Any = None, max_rtt: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/tool/ping``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, address=address, interval=interval, size=size, ttl=ttl, dscp=dscp, do_not_fragment=do_not_fragment, src_address=src_address, arp_ping=arp_ping, count=count, nd_ping=nd_ping, interface=interface, vrf=vrf, seq=seq, host=host, time=time, status=status, sent=sent, received=received, packet_loss=packet_loss, min_rtt=min_rtt, avg_rtt=avg_rtt, max_rtt=max_rtt, **kwargs)
