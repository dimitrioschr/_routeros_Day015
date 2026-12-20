"""RouterOS CLI command ``/tool/ping``.

Sends ICMP echo requests (IPv4) or ICMPv6 echo requests (IPv6) to a host and shows each reply with its round-trip time, TTL and status, then a summary. /ping is the short form of /tool/ping. With arp-ping or nd-ping,...
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'tool/ping'
__all__ = ['ping']


def ping(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/tool/ping``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
