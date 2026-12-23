"""RouterOS CLI command ``/interface/lte/show-capabilities``.

RouterOS command reference for /interface/lte/show-capabilities.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/lte/show-capabilities'
__all__ = ['show_capabilities']


@_command(__routeros_path__)
def show_capabilities(*args: _Any, modem_bus_location: _Any = None, cell_scan: _Any = None, network_scan: _Any = None, roaming_barring: _Any = None, apn_address_family: _Any = None, max_apn_count: _Any = None, rat_modes: _Any = None, band_selection: _Any = None, lte_bands: _Any = None, nr_bands: _Any = None, passthrough: _Any = None, esim_detected: _Any = None, firmware_upgrade: _Any = None, lte_attach_config: _Any = None, at_chat: _Any = None, framed_route_apn: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/lte/show-capabilities``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, modem_bus_location=modem_bus_location, cell_scan=cell_scan, network_scan=network_scan, roaming_barring=roaming_barring, apn_address_family=apn_address_family, max_apn_count=max_apn_count, rat_modes=rat_modes, band_selection=band_selection, lte_bands=lte_bands, nr_bands=nr_bands, passthrough=passthrough, esim_detected=esim_detected, firmware_upgrade=firmware_upgrade, lte_attach_config=lte_attach_config, at_chat=at_chat, framed_route_apn=framed_route_apn, **kwargs)
