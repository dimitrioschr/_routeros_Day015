"""RouterOS CLI command ``/interface/lte/apn/comment``.

Built-in ``comment`` verb for menu ``/interface/lte/apn``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/lte/apn/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, name: _Any = None, apn: _Any = None, use_peer_dns: _Any = None, use_network_apn: _Any = None, add_default_route: _Any = None, default_route_distance: _Any = None, ip_type: _Any = None, authentication: _Any = None, user: _Any = None, password: _Any = None, passthrough_interface: _Any = None, passthrough_mac: _Any = None, passthrough_subnet_size: _Any = None, ipv6_interface: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/lte/apn/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, apn=apn, use_peer_dns=use_peer_dns, use_network_apn=use_network_apn, add_default_route=add_default_route, default_route_distance=default_route_distance, ip_type=ip_type, authentication=authentication, user=user, password=password, passthrough_interface=passthrough_interface, passthrough_mac=passthrough_mac, passthrough_subnet_size=passthrough_subnet_size, ipv6_interface=ipv6_interface, **kwargs)
