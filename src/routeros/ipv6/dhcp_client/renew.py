"""RouterOS CLI command ``/ipv6/dhcp-client/renew``.

Renews the current addresses and prefixes immediately, without waiting for the renewal time. If the server does not answer, the client keeps its address and prefix while it retries.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ipv6/dhcp-client/renew'
__all__ = ['renew']


@_command(__routeros_path__)
def renew(*args: _Any, interface: _Any = None, request: _Any = None, accept_prefix_without_address: _Any = None, add_default_route: _Any = None, default_route_distance: _Any = None, default_route_tables: _Any = None, check_gateway: _Any = None, use_peer_dns: _Any = None, use_interface_duid: _Any = None, custom_duid: _Any = None, validate_server_duid: _Any = None, rapid_commit: _Any = None, allow_reconfigure: _Any = None, dhcp_options: _Any = None, pool_name: _Any = None, pool_prefix_length: _Any = None, prefix_hint: _Any = None, prefix_address_lists: _Any = None, script: _Any = None, custom_iapd_id: _Any = None, custom_iana_id: _Any = None, status: _Any = None, duid: _Any = None, dhcp_server_v6: _Any = None, prefix: _Any = None, address: _Any = None, reconfigure_key: _Any = None, reconfigure_last_counter: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ipv6/dhcp-client/renew``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, interface=interface, request=request, accept_prefix_without_address=accept_prefix_without_address, add_default_route=add_default_route, default_route_distance=default_route_distance, default_route_tables=default_route_tables, check_gateway=check_gateway, use_peer_dns=use_peer_dns, use_interface_duid=use_interface_duid, custom_duid=custom_duid, validate_server_duid=validate_server_duid, rapid_commit=rapid_commit, allow_reconfigure=allow_reconfigure, dhcp_options=dhcp_options, pool_name=pool_name, pool_prefix_length=pool_prefix_length, prefix_hint=prefix_hint, prefix_address_lists=prefix_address_lists, script=script, custom_iapd_id=custom_iapd_id, custom_iana_id=custom_iana_id, status=status, duid=duid, dhcp_server_v6=dhcp_server_v6, prefix=prefix, address=address, reconfigure_key=reconfigure_key, reconfigure_last_counter=reconfigure_last_counter, **kwargs)
