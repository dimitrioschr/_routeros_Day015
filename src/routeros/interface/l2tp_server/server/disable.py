"""RouterOS CLI command ``/interface/l2tp-server/server/disable``.

Built-in ``disable`` verb for menu ``/interface/l2tp-server/server``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/l2tp-server/server/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, enabled: _Any = None, max_mtu: _Any = None, max_mru: _Any = None, mrru: _Any = None, authentication: _Any = None, keepalive_timeout: _Any = None, max_sessions: _Any = None, default_profile: _Any = None, use_ipsec: _Any = None, ipsec_secret: _Any = None, caller_id_type: _Any = None, one_session_per_host: _Any = None, allow_fast_path: _Any = None, l2tpv3_circuit_id: _Any = None, l2tpv3_cookie_length: _Any = None, l2tpv3_digest_hash: _Any = None, l2tpv3_ether_interface_list: _Any = None, accept_pseudowire_type: _Any = None, accept_proto_version: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/l2tp-server/server/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, enabled=enabled, max_mtu=max_mtu, max_mru=max_mru, mrru=mrru, authentication=authentication, keepalive_timeout=keepalive_timeout, max_sessions=max_sessions, default_profile=default_profile, use_ipsec=use_ipsec, ipsec_secret=ipsec_secret, caller_id_type=caller_id_type, one_session_per_host=one_session_per_host, allow_fast_path=allow_fast_path, l2tpv3_circuit_id=l2tpv3_circuit_id, l2tpv3_cookie_length=l2tpv3_cookie_length, l2tpv3_digest_hash=l2tpv3_digest_hash, l2tpv3_ether_interface_list=l2tpv3_ether_interface_list, accept_pseudowire_type=accept_pseudowire_type, accept_proto_version=accept_proto_version, **kwargs)
