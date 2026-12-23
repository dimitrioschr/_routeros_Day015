"""RouterOS CLI command ``/interface/ppp-client/disable``.

Built-in ``disable`` verb for menu ``/interface/ppp-client``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/ppp-client/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, name: _Any = None, max_mtu: _Any = None, max_mru: _Any = None, mrru: _Any = None, port: _Any = None, data_channel: _Any = None, info_channel: _Any = None, network_mode: _Any = None, apn: _Any = None, pin: _Any = None, user: _Any = None, password: _Any = None, remote_address: _Any = None, profile: _Any = None, phone: _Any = None, dial_command: _Any = None, modem_init: _Any = None, null_modem: _Any = None, dial_on_demand: _Any = None, add_default_route: _Any = None, default_route_distance: _Any = None, use_peer_dns: _Any = None, keepalive_timeout: _Any = None, allow: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/ppp-client/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, max_mtu=max_mtu, max_mru=max_mru, mrru=mrru, port=port, data_channel=data_channel, info_channel=info_channel, network_mode=network_mode, apn=apn, pin=pin, user=user, password=password, remote_address=remote_address, profile=profile, phone=phone, dial_command=dial_command, modem_init=modem_init, null_modem=null_modem, dial_on_demand=dial_on_demand, add_default_route=add_default_route, default_route_distance=default_route_distance, use_peer_dns=use_peer_dns, keepalive_timeout=keepalive_timeout, allow=allow, **kwargs)
