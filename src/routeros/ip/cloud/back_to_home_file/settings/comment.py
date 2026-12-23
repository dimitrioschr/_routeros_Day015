"""RouterOS CLI command ``/ip/cloud/back-to-home-file/settings/comment``.

Built-in ``comment`` verb for menu ``/ip/cloud/back-to-home-file/settings``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/cloud/back-to-home-file/settings/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, prefer_relay_code: _Any = None, enabled: _Any = None, dns_name: _Any = None, status: _Any = None, relay_rtts: _Any = None, relay_ipv4_status: _Any = None, relay_ipv6_status: _Any = None, relay_regions: _Any = None, relay_addresses: _Any = None, relay_addresses_ipv6: _Any = None, certificate: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/cloud/back-to-home-file/settings/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, prefer_relay_code=prefer_relay_code, enabled=enabled, dns_name=dns_name, status=status, relay_rtts=relay_rtts, relay_ipv4_status=relay_ipv4_status, relay_ipv6_status=relay_ipv6_status, relay_regions=relay_regions, relay_addresses=relay_addresses, relay_addresses_ipv6=relay_addresses_ipv6, certificate=certificate, **kwargs)
