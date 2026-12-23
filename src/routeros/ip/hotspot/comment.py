"""RouterOS CLI command ``/ip/hotspot/comment``.

Built-in ``comment`` verb for menu ``/ip/hotspot``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/hotspot/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, name: _Any = None, interface: _Any = None, address_pool: _Any = None, profile: _Any = None, idle_timeout: _Any = None, keepalive_timeout: _Any = None, login_timeout: _Any = None, addresses_per_mac: _Any = None, ip_of_dns_name: _Any = None, proxy_status: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/hotspot/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, interface=interface, address_pool=address_pool, profile=profile, idle_timeout=idle_timeout, keepalive_timeout=keepalive_timeout, login_timeout=login_timeout, addresses_per_mac=addresses_per_mac, ip_of_dns_name=ip_of_dns_name, proxy_status=proxy_status, **kwargs)
