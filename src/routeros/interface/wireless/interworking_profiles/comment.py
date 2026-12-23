"""RouterOS CLI command ``/interface/wireless/interworking-profiles/comment``.

Built-in ``comment`` verb for menu ``/interface/wireless/interworking-profiles``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/wireless/interworking-profiles/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, name: _Any = None, network_type: _Any = None, internet: _Any = None, asra: _Any = None, esr: _Any = None, uesa: _Any = None, venue: _Any = None, hessid: _Any = None, hotspot20: _Any = None, hotspot20_dgaf: _Any = None, roaming_ois: _Any = None, venue_names: _Any = None, authentication_types: _Any = None, ipv4_availability: _Any = None, ipv6_availability: _Any = None, realms: _Any = None, realms_raw: _Any = None, _3gpp_raw: _Any = None, _3gpp_info: _Any = None, domain_names: _Any = None, operator_names: _Any = None, wan_status: _Any = None, wan_symmetric: _Any = None, wan_at_capacity: _Any = None, wan_downlink: _Any = None, wan_uplink: _Any = None, wan_downlink_load: _Any = None, wan_uplink_load: _Any = None, wan_measurement_duration: _Any = None, connection_capabilities: _Any = None, operational_classes: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/wireless/interworking-profiles/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, network_type=network_type, internet=internet, asra=asra, esr=esr, uesa=uesa, venue=venue, hessid=hessid, hotspot20=hotspot20, hotspot20_dgaf=hotspot20_dgaf, roaming_ois=roaming_ois, venue_names=venue_names, authentication_types=authentication_types, ipv4_availability=ipv4_availability, ipv6_availability=ipv6_availability, realms=realms, realms_raw=realms_raw, _3gpp_raw=_3gpp_raw, _3gpp_info=_3gpp_info, domain_names=domain_names, operator_names=operator_names, wan_status=wan_status, wan_symmetric=wan_symmetric, wan_at_capacity=wan_at_capacity, wan_downlink=wan_downlink, wan_uplink=wan_uplink, wan_downlink_load=wan_downlink_load, wan_uplink_load=wan_uplink_load, wan_measurement_duration=wan_measurement_duration, connection_capabilities=connection_capabilities, operational_classes=operational_classes, **kwargs)
