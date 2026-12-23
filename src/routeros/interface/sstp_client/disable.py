"""RouterOS CLI command ``/interface/sstp-client/disable``.

Built-in ``disable`` verb for menu ``/interface/sstp-client``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/sstp-client/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, name: _Any = None, max_mtu: _Any = None, max_mru: _Any = None, mrru: _Any = None, connect_to: _Any = None, port: _Any = None, http_proxy: _Any = None, proxy_port: _Any = None, certificate: _Any = None, verify_server_certificate: _Any = None, verify_server_address_from_certificate: _Any = None, user: _Any = None, password: _Any = None, profile: _Any = None, keepalive_timeout: _Any = None, add_default_route: _Any = None, default_route_distance: _Any = None, dial_on_demand: _Any = None, authentication: _Any = None, pfs: _Any = None, tls_version: _Any = None, ciphers: _Any = None, add_sni: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/sstp-client/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, max_mtu=max_mtu, max_mru=max_mru, mrru=mrru, connect_to=connect_to, port=port, http_proxy=http_proxy, proxy_port=proxy_port, certificate=certificate, verify_server_certificate=verify_server_certificate, verify_server_address_from_certificate=verify_server_address_from_certificate, user=user, password=password, profile=profile, keepalive_timeout=keepalive_timeout, add_default_route=add_default_route, default_route_distance=default_route_distance, dial_on_demand=dial_on_demand, authentication=authentication, pfs=pfs, tls_version=tls_version, ciphers=ciphers, add_sni=add_sni, **kwargs)
