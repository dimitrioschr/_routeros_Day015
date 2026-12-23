"""RouterOS CLI command ``/interface/ovpn-server/server/comment``.

Built-in ``comment`` verb for menu ``/interface/ovpn-server/server``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/ovpn-server/server/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, name: _Any = None, port: _Any = None, mode: _Any = None, protocol: _Any = None, netmask: _Any = None, mac_address: _Any = None, max_mtu: _Any = None, keepalive_timeout: _Any = None, default_profile: _Any = None, certificate: _Any = None, require_client_certificate: _Any = None, tls_version: _Any = None, auth: _Any = None, cipher: _Any = None, reneg_sec: _Any = None, redirect_gateway: _Any = None, push_routes: _Any = None, push_routes_ipv6: _Any = None, enable_tun_ipv6: _Any = None, tun_server_ipv6: _Any = None, ipv6_prefix_len: _Any = None, vrf: _Any = None, user_auth_method: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/ovpn-server/server/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, port=port, mode=mode, protocol=protocol, netmask=netmask, mac_address=mac_address, max_mtu=max_mtu, keepalive_timeout=keepalive_timeout, default_profile=default_profile, certificate=certificate, require_client_certificate=require_client_certificate, tls_version=tls_version, auth=auth, cipher=cipher, reneg_sec=reneg_sec, redirect_gateway=redirect_gateway, push_routes=push_routes, push_routes_ipv6=push_routes_ipv6, enable_tun_ipv6=enable_tun_ipv6, tun_server_ipv6=tun_server_ipv6, ipv6_prefix_len=ipv6_prefix_len, vrf=vrf, user_auth_method=user_auth_method, **kwargs)
