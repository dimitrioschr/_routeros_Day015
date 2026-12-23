"""RouterOS CLI command ``/interface/wireguard/peers/disable``.

Built-in ``disable`` verb for menu ``/interface/wireguard/peers``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/wireguard/peers/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, interface: _Any = None, name: _Any = None, public_key: _Any = None, private_key: _Any = None, endpoint_address: _Any = None, endpoint_port: _Any = None, allowed_address: _Any = None, preshared_key: _Any = None, persistent_keepalive: _Any = None, client_address: _Any = None, client_dns: _Any = None, client_endpoint: _Any = None, client_keepalive: _Any = None, client_listen_port: _Any = None, client_allowed_address: _Any = None, client_mtu: _Any = None, responder: _Any = None, current_endpoint_address: _Any = None, current_endpoint_port: _Any = None, rx: _Any = None, tx: _Any = None, last_handshake: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/wireguard/peers/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, interface=interface, name=name, public_key=public_key, private_key=private_key, endpoint_address=endpoint_address, endpoint_port=endpoint_port, allowed_address=allowed_address, preshared_key=preshared_key, persistent_keepalive=persistent_keepalive, client_address=client_address, client_dns=client_dns, client_endpoint=client_endpoint, client_keepalive=client_keepalive, client_listen_port=client_listen_port, client_allowed_address=client_allowed_address, client_mtu=client_mtu, responder=responder, current_endpoint_address=current_endpoint_address, current_endpoint_port=current_endpoint_port, rx=rx, tx=tx, last_handshake=last_handshake, **kwargs)
