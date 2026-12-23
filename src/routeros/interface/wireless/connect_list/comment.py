"""RouterOS CLI command ``/interface/wireless/connect-list/comment``.

Built-in ``comment`` verb for menu ``/interface/wireless/connect-list``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/wireless/connect-list/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, interface: _Any = None, connect: _Any = None, mac_address: _Any = None, ssid: _Any = None, signal_range: _Any = None, allow_signal_out_of_range: _Any = None, area_prefix: _Any = None, security_profile: _Any = None, wireless_protocol: _Any = None, interworking: _Any = None, iw_network_type: _Any = None, iw_venue: _Any = None, iw_hessid: _Any = None, iw_internet: _Any = None, iw_asra: _Any = None, iw_esr: _Any = None, iw_uesa: _Any = None, iw_hotspot20: _Any = None, iw_hotspot20_dgaf: _Any = None, iw_roaming_ois: _Any = None, iw_authentication_types: _Any = None, iw_ipv4_availability: _Any = None, iw_ipv6_availability: _Any = None, iw_realms: _Any = None, _3gpp: _Any = None, iw_connection_capabilities: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/wireless/connect-list/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, interface=interface, connect=connect, mac_address=mac_address, ssid=ssid, signal_range=signal_range, allow_signal_out_of_range=allow_signal_out_of_range, area_prefix=area_prefix, security_profile=security_profile, wireless_protocol=wireless_protocol, interworking=interworking, iw_network_type=iw_network_type, iw_venue=iw_venue, iw_hessid=iw_hessid, iw_internet=iw_internet, iw_asra=iw_asra, iw_esr=iw_esr, iw_uesa=iw_uesa, iw_hotspot20=iw_hotspot20, iw_hotspot20_dgaf=iw_hotspot20_dgaf, iw_roaming_ois=iw_roaming_ois, iw_authentication_types=iw_authentication_types, iw_ipv4_availability=iw_ipv4_availability, iw_ipv6_availability=iw_ipv6_availability, iw_realms=iw_realms, _3gpp=_3gpp, iw_connection_capabilities=iw_connection_capabilities, **kwargs)
