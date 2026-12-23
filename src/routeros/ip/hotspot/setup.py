"""RouterOS CLI command ``/ip/hotspot/setup``.

The /ip/hotspot/setup command asks the questions below and creates a HotSpot server, its server profile, the first user, and, where they are missing, the IP address, the IP pool, the DHCP server, and the masquerade...
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/hotspot/setup'
__all__ = ['setup']


@_command(__routeros_path__)
def setup(*args: _Any, interface: _Any = None, address: _Any = None, masq: _Any = None, pool: _Any = None, ssl_cert: _Any = None, passphrase: _Any = None, smtp_server: _Any = None, use_dnscache: _Any = None, dns_server: _Any = None, dns_name: _Any = None, username: _Any = None, password: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/hotspot/setup``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, interface=interface, address=address, masq=masq, pool=pool, ssl_cert=ssl_cert, passphrase=passphrase, smtp_server=smtp_server, use_dnscache=use_dnscache, dns_server=dns_server, dns_name=dns_name, username=username, password=password, **kwargs)
