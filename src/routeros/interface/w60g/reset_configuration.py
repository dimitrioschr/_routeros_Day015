"""RouterOS CLI command ``/interface/w60g/reset-configuration``.

RouterOS command reference for /interface/w60g/reset-configuration.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/w60g/reset-configuration'
__all__ = ['reset_configuration']


@_command(__routeros_path__)
def reset_configuration(*args: _Any, name: _Any = None, mtu: _Any = None, l2mtu: _Any = None, mac_address: _Any = None, arp: _Any = None, arp_timeout: _Any = None, region: _Any = None, mode: _Any = None, ssid: _Any = None, frequency: _Any = None, scan_list: _Any = None, password: _Any = None, tx_sector: _Any = None, put_stations_in_bridge: _Any = None, isolate_stations: _Any = None, mdmg_fix: _Any = None, default_name: _Any = None, default_scan_list: _Any = None, beamforming_event: _Any = None, tx_io_msdu: _Any = None, tx_sw_msdu: _Any = None, tx_fw_msdu: _Any = None, tx_ppdu: _Any = None, tx_ppdu_from_q: _Any = None, tx_mpdu_new: _Any = None, tx_mpdu_total: _Any = None, tx_mpdu_retry: _Any = None, rx_ppdu: _Any = None, rx_mpdu_crc_err: _Any = None, rx_mpdu_crc_ok: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/w60g/reset-configuration``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, mtu=mtu, l2mtu=l2mtu, mac_address=mac_address, arp=arp, arp_timeout=arp_timeout, region=region, mode=mode, ssid=ssid, frequency=frequency, scan_list=scan_list, password=password, tx_sector=tx_sector, put_stations_in_bridge=put_stations_in_bridge, isolate_stations=isolate_stations, mdmg_fix=mdmg_fix, default_name=default_name, default_scan_list=default_scan_list, beamforming_event=beamforming_event, tx_io_msdu=tx_io_msdu, tx_sw_msdu=tx_sw_msdu, tx_fw_msdu=tx_fw_msdu, tx_ppdu=tx_ppdu, tx_ppdu_from_q=tx_ppdu_from_q, tx_mpdu_new=tx_mpdu_new, tx_mpdu_total=tx_mpdu_total, tx_mpdu_retry=tx_mpdu_retry, rx_ppdu=rx_ppdu, rx_mpdu_crc_err=rx_mpdu_crc_err, rx_mpdu_crc_ok=rx_mpdu_crc_ok, **kwargs)
