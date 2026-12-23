"""RouterOS CLI command ``/interface/wifi/registration-table/disable``.

Built-in ``disable`` verb for menu ``/interface/wifi/registration-table``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/wifi/registration-table/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, interface: _Any = None, ssid: _Any = None, mac_address: _Any = None, dhcp_address: _Any = None, dhcp_hostname: _Any = None, uptime: _Any = None, last_activity: _Any = None, signal: _Any = None, signal_per_link: _Any = None, auth_type: _Any = None, mfp: _Any = None, band: _Any = None, mld_interfaces: _Any = None, mld_link_addresses: _Any = None, tx_rate: _Any = None, rx_rate: _Any = None, tx_rate_per_link: _Any = None, rx_rate_per_link: _Any = None, packets: _Any = None, tx_packets_per_link: _Any = None, rx_packets_per_link: _Any = None, bytes: _Any = None, tx_bytes_per_link: _Any = None, rx_bytes_per_link: _Any = None, tx_bits_per_second: _Any = None, rx_bits_per_second: _Any = None, tx_bits_per_second_per_link: _Any = None, rx_bits_per_second_per_link: _Any = None, vlan_id: _Any = None, eap_identity: _Any = None, eap_username: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/wifi/registration-table/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, interface=interface, ssid=ssid, mac_address=mac_address, dhcp_address=dhcp_address, dhcp_hostname=dhcp_hostname, uptime=uptime, last_activity=last_activity, signal=signal, signal_per_link=signal_per_link, auth_type=auth_type, mfp=mfp, band=band, mld_interfaces=mld_interfaces, mld_link_addresses=mld_link_addresses, tx_rate=tx_rate, rx_rate=rx_rate, tx_rate_per_link=tx_rate_per_link, rx_rate_per_link=rx_rate_per_link, packets=packets, tx_packets_per_link=tx_packets_per_link, rx_packets_per_link=rx_packets_per_link, bytes=bytes, tx_bytes_per_link=tx_bytes_per_link, rx_bytes_per_link=rx_bytes_per_link, tx_bits_per_second=tx_bits_per_second, rx_bits_per_second=rx_bits_per_second, tx_bits_per_second_per_link=tx_bits_per_second_per_link, rx_bits_per_second_per_link=rx_bits_per_second_per_link, vlan_id=vlan_id, eap_identity=eap_identity, eap_username=eap_username, **kwargs)
