"""RouterOS CLI command ``/interface/l2tp-ether/disable``.

Built-in ``disable`` verb for menu ``/interface/l2tp-ether``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/l2tp-ether/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, name: _Any = None, mtu: _Any = None, connect_to: _Any = None, mac_address: _Any = None, use_ipsec: _Any = None, ipsec_secret: _Any = None, allow_fast_path: _Any = None, l2tp_proto_version: _Any = None, circuit_id: _Any = None, cookie_length: _Any = None, digest_hash: _Any = None, use_l2_specific_sublayer: _Any = None, local_address: _Any = None, local_tunnel_id: _Any = None, local_session_id: _Any = None, remote_tunnel_id: _Any = None, remote_session_id: _Any = None, peer_cookie: _Any = None, send_cookie: _Any = None, unmanaged_mode: _Any = None, actual_mtu: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/l2tp-ether/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, mtu=mtu, connect_to=connect_to, mac_address=mac_address, use_ipsec=use_ipsec, ipsec_secret=ipsec_secret, allow_fast_path=allow_fast_path, l2tp_proto_version=l2tp_proto_version, circuit_id=circuit_id, cookie_length=cookie_length, digest_hash=digest_hash, use_l2_specific_sublayer=use_l2_specific_sublayer, local_address=local_address, local_tunnel_id=local_tunnel_id, local_session_id=local_session_id, remote_tunnel_id=remote_tunnel_id, remote_session_id=remote_session_id, peer_cookie=peer_cookie, send_cookie=send_cookie, unmanaged_mode=unmanaged_mode, actual_mtu=actual_mtu, **kwargs)
