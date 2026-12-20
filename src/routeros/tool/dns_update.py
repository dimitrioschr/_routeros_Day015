"""RouterOS CLI command ``/tool/dns-update``.

Sends one dynamic DNS update (RFC 2136), signed with a TSIG hmac-md5 key, to the authoritative DNS server of a zone, and points a name in the zone at an IPv4 address. The update replaces the A records of the name....
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'tool/dns-update'
__all__ = ['dns_update']


def dns_update(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/tool/dns-update``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
