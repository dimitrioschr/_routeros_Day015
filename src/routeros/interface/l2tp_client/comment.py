"""RouterOS CLI command ``/interface/l2tp-client/comment``.

Built-in ``comment`` verb for menu ``/interface/l2tp-client``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/l2tp-client/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, name: _Any = None, max_mtu: _Any = None, max_mru: _Any = None, mrru: _Any = None, connect_to: _Any = None, user: _Any = None, password: _Any = None, profile: _Any = None, keepalive_timeout: _Any = None, src_address: _Any = None, use_peer_dns: _Any = None, use_ipsec: _Any = None, ipsec_secret: _Any = None, allow_fast_path: _Any = None, add_default_route: _Any = None, default_route_distance: _Any = None, dial_on_demand: _Any = None, allow: _Any = None, random_source_port: _Any = None, l2tp_proto_version: _Any = None, l2tpv3_circuit_id: _Any = None, l2tpv3_cookie_length: _Any = None, l2tpv3_digest_hash: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/l2tp-client/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, max_mtu=max_mtu, max_mru=max_mru, mrru=mrru, connect_to=connect_to, user=user, password=password, profile=profile, keepalive_timeout=keepalive_timeout, src_address=src_address, use_peer_dns=use_peer_dns, use_ipsec=use_ipsec, ipsec_secret=ipsec_secret, allow_fast_path=allow_fast_path, add_default_route=add_default_route, default_route_distance=default_route_distance, dial_on_demand=dial_on_demand, allow=allow, random_source_port=random_source_port, l2tp_proto_version=l2tp_proto_version, l2tpv3_circuit_id=l2tpv3_circuit_id, l2tpv3_cookie_length=l2tpv3_cookie_length, l2tpv3_digest_hash=l2tpv3_digest_hash, **kwargs)
