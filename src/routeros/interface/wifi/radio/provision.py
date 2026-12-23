"""RouterOS CLI command ``/interface/wifi/radio/provision``.

RouterOS command reference for /interface/wifi/radio/provision.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/wifi/radio/provision'
__all__ = ['provision']


@_command(__routeros_path__)
def provision(*args: _Any, cap: _Any = None, radio_mac: _Any = None, tx_chains: _Any = None, rx_chains: _Any = None, bands: _Any = None, ciphers: _Any = None, min_antenna_gain: _Any = None, countries: _Any = None, _2g_channels: _Any = None, _5g_channels: _Any = None, _6g_channels: _Any = None, _60g_channels: _Any = None, s1g_channels: _Any = None, max_vlans: _Any = None, max_interfaces: _Any = None, max_station_interfaces: _Any = None, max_peers: _Any = None, hw_type: _Any = None, hw_caps: _Any = None, ml_group: _Any = None, interface: _Any = None, current_country: _Any = None, current_halow_regdom: _Any = None, current_channels: _Any = None, current_gopclasses: _Any = None, current_max_reg_power: _Any = None, afc_deployment: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/wifi/radio/provision``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, cap=cap, radio_mac=radio_mac, tx_chains=tx_chains, rx_chains=rx_chains, bands=bands, ciphers=ciphers, min_antenna_gain=min_antenna_gain, countries=countries, _2g_channels=_2g_channels, _5g_channels=_5g_channels, _6g_channels=_6g_channels, _60g_channels=_60g_channels, s1g_channels=s1g_channels, max_vlans=max_vlans, max_interfaces=max_interfaces, max_station_interfaces=max_station_interfaces, max_peers=max_peers, hw_type=hw_type, hw_caps=hw_caps, ml_group=ml_group, interface=interface, current_country=current_country, current_halow_regdom=current_halow_regdom, current_channels=current_channels, current_gopclasses=current_gopclasses, current_max_reg_power=current_max_reg_power, afc_deployment=afc_deployment, **kwargs)
