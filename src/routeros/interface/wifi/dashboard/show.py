"""RouterOS CLI command ``/interface/wifi/dashboard/show``.

RouterOS command reference for /interface/wifi/dashboard/show.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/wifi/dashboard/show'
__all__ = ['show']


@_command(__routeros_path__)
def show(*args: _Any, interface: _Any = None, ifaces: _Any = None, aps_total: _Any = None, aps_run: _Any = None, slaveaps_total: _Any = None, aps_2g: _Any = None, aps_5g: _Any = None, aps_6g: _Any = None, aps_be: _Any = None, aps_ax: _Any = None, aps_ac: _Any = None, aps_n: _Any = None, aps_ofdm: _Any = None, stas_total: _Any = None, stas_2ghz: _Any = None, stas_5ghz: _Any = None, stas_6ghz: _Any = None, stas_open: _Any = None, stas_wpa: _Any = None, stas_wpa2: _Any = None, stas_wpa3: _Any = None, stas_eap: _Any = None, stas_ft: _Any = None, stas_be: _Any = None, stas_ax: _Any = None, stas_ac: _Any = None, stas_n: _Any = None, stas_ofdm: _Any = None, bw_total_down: _Any = None, bw_total_up: _Any = None, ap_freqs: _Any = None, sta_freqs: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/wifi/dashboard/show``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, interface=interface, ifaces=ifaces, aps_total=aps_total, aps_run=aps_run, slaveaps_total=slaveaps_total, aps_2g=aps_2g, aps_5g=aps_5g, aps_6g=aps_6g, aps_be=aps_be, aps_ax=aps_ax, aps_ac=aps_ac, aps_n=aps_n, aps_ofdm=aps_ofdm, stas_total=stas_total, stas_2ghz=stas_2ghz, stas_5ghz=stas_5ghz, stas_6ghz=stas_6ghz, stas_open=stas_open, stas_wpa=stas_wpa, stas_wpa2=stas_wpa2, stas_wpa3=stas_wpa3, stas_eap=stas_eap, stas_ft=stas_ft, stas_be=stas_be, stas_ax=stas_ax, stas_ac=stas_ac, stas_n=stas_n, stas_ofdm=stas_ofdm, bw_total_down=bw_total_down, bw_total_up=bw_total_up, ap_freqs=ap_freqs, sta_freqs=sta_freqs, **kwargs)
