"""RouterOS CLI command ``/ip/dhcp-client/renew``.

Renews the current lease immediately, without waiting for half of the lease time. If the server does not answer, the client continues with rebinding and keeps its address until the lease expires.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/dhcp-client/renew'
__all__ = ['renew']


@_command(__routeros_path__)
def renew(*args: _Any, name: _Any = None, interface: _Any = None, add_default_route: _Any = None, default_route_distance: _Any = None, default_route_tables: _Any = None, check_gateway: _Any = None, use_peer_dns: _Any = None, use_peer_ntp: _Any = None, allow_reconfigure: _Any = None, vlan_priority: _Any = None, dscp: _Any = None, use_broadcast: _Any = None, dhcp_options: _Any = None, script: _Any = None, custom_source_mac_address: _Any = None, custom_hostname_suffix: _Any = None, status: _Any = None, address: _Any = None, netmask: _Any = None, gateway: _Any = None, dhcp_server: _Any = None, primary_dns: _Any = None, secondary_dns: _Any = None, primary_ntp: _Any = None, secondary_ntp: _Any = None, cmr_address: _Any = None, caps_managers: _Any = None, reconfigure_key: _Any = None, reconfigure_last_counter: _Any = None, expires_after: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/dhcp-client/renew``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, interface=interface, add_default_route=add_default_route, default_route_distance=default_route_distance, default_route_tables=default_route_tables, check_gateway=check_gateway, use_peer_dns=use_peer_dns, use_peer_ntp=use_peer_ntp, allow_reconfigure=allow_reconfigure, vlan_priority=vlan_priority, dscp=dscp, use_broadcast=use_broadcast, dhcp_options=dhcp_options, script=script, custom_source_mac_address=custom_source_mac_address, custom_hostname_suffix=custom_hostname_suffix, status=status, address=address, netmask=netmask, gateway=gateway, dhcp_server=dhcp_server, primary_dns=primary_dns, secondary_dns=secondary_dns, primary_ntp=primary_ntp, secondary_ntp=secondary_ntp, cmr_address=cmr_address, caps_managers=caps_managers, reconfigure_key=reconfigure_key, reconfigure_last_counter=reconfigure_last_counter, expires_after=expires_after, **kwargs)
