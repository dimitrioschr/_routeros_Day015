"""RouterOS CLI command ``/interface/pppoe-client/disable``.

Built-in ``disable`` verb for menu ``/interface/pppoe-client``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/pppoe-client/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, name: _Any = None, max_mtu: _Any = None, max_mru: _Any = None, mrru: _Any = None, interface: _Any = None, user: _Any = None, password: _Any = None, profile: _Any = None, keepalive_timeout: _Any = None, service_name: _Any = None, ac_name: _Any = None, add_default_route: _Any = None, default_route_distance: _Any = None, dial_on_demand: _Any = None, use_peer_dns: _Any = None, allow: _Any = None, host_uniq: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/pppoe-client/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, max_mtu=max_mtu, max_mru=max_mru, mrru=mrru, interface=interface, user=user, password=password, profile=profile, keepalive_timeout=keepalive_timeout, service_name=service_name, ac_name=ac_name, add_default_route=add_default_route, default_route_distance=default_route_distance, dial_on_demand=dial_on_demand, use_peer_dns=use_peer_dns, allow=allow, host_uniq=host_uniq, **kwargs)
