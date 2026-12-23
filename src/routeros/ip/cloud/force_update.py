"""RouterOS CLI command ``/ip/cloud/force-update``.

Sends a DDNS update to the cloud server right away, for example after the internet connection changed. It does nothing while DDNS is off (ddns-enabled=auto without Back To Home), and it does not set the clock.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/cloud/force-update'
__all__ = ['force_update']


@_command(__routeros_path__)
def force_update(*args: _Any, ddns_enabled: _Any = None, ddns_update_interval: _Any = None, update_time: _Any = None, back_to_home_vpn: _Any = None, vpn_prefer_relay_code: _Any = None, public_address: _Any = None, public_address_ipv6: _Any = None, dns_name: _Any = None, status: _Any = None, vpn_dns_name: _Any = None, vpn_port: _Any = None, vpn_status: _Any = None, vpn_relay_rtts: _Any = None, vpn_relay_ipv4_status: _Any = None, vpn_relay_ipv6_status: _Any = None, vpn_relay_regions: _Any = None, vpn_relay_addresses: _Any = None, vpn_relay_addresses_ipv6: _Any = None, vpn_private_key: _Any = None, vpn_public_key: _Any = None, vpn_peer_private_key: _Any = None, vpn_peer_public_key: _Any = None, vpn_interface: _Any = None, vpn_wireguard_client_config: _Any = None, vpn_wireguard_client_config_qrcode: _Any = None, warning: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/cloud/force-update``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, ddns_enabled=ddns_enabled, ddns_update_interval=ddns_update_interval, update_time=update_time, back_to_home_vpn=back_to_home_vpn, vpn_prefer_relay_code=vpn_prefer_relay_code, public_address=public_address, public_address_ipv6=public_address_ipv6, dns_name=dns_name, status=status, vpn_dns_name=vpn_dns_name, vpn_port=vpn_port, vpn_status=vpn_status, vpn_relay_rtts=vpn_relay_rtts, vpn_relay_ipv4_status=vpn_relay_ipv4_status, vpn_relay_ipv6_status=vpn_relay_ipv6_status, vpn_relay_regions=vpn_relay_regions, vpn_relay_addresses=vpn_relay_addresses, vpn_relay_addresses_ipv6=vpn_relay_addresses_ipv6, vpn_private_key=vpn_private_key, vpn_public_key=vpn_public_key, vpn_peer_private_key=vpn_peer_private_key, vpn_peer_public_key=vpn_peer_public_key, vpn_interface=vpn_interface, vpn_wireguard_client_config=vpn_wireguard_client_config, vpn_wireguard_client_config_qrcode=vpn_wireguard_client_config_qrcode, warning=warning, **kwargs)
