"""RouterOS CLI command ``/tool/dns-update``.

Sends one dynamic DNS update (RFC 2136), signed with a TSIG hmac-md5 key, to the authoritative DNS server of a zone, and points a name in the zone at an IPv4 address. The update replaces the A records of the name....
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'tool/dns-update'
__all__ = ['dns_update']


@_command(__routeros_path__)
def dns_update(*args: _Any, dns_server: _Any = None, zone: _Any = None, name: _Any = None, address: _Any = None, key_name: _Any = None, key: _Any = None, ttl: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/tool/dns-update``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, dns_server=dns_server, zone=zone, name=name, address=address, key_name=key_name, key=key, ttl=ttl, **kwargs)
