"""RouterOS CLI command ``/interface/ovpn-client/comment``.

Built-in ``comment`` verb for menu ``/interface/ovpn-client``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/ovpn-client/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, name: _Any = None, mac_address: _Any = None, max_mtu: _Any = None, connect_to: _Any = None, port: _Any = None, mode: _Any = None, protocol: _Any = None, user: _Any = None, password: _Any = None, profile: _Any = None, certificate: _Any = None, verify_server_certificate: _Any = None, tls_version: _Any = None, auth: _Any = None, cipher: _Any = None, use_peer_dns: _Any = None, add_default_route: _Any = None, route_nopull: _Any = None, disconnect_notify: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/ovpn-client/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, mac_address=mac_address, max_mtu=max_mtu, connect_to=connect_to, port=port, mode=mode, protocol=protocol, user=user, password=password, profile=profile, certificate=certificate, verify_server_certificate=verify_server_certificate, tls_version=tls_version, auth=auth, cipher=cipher, use_peer_dns=use_peer_dns, add_default_route=add_default_route, route_nopull=route_nopull, disconnect_notify=disconnect_notify, **kwargs)
