"""RouterOS CLI command ``/interface/wifi/flat-snoop``.

Surveys APs and stations: monitors frequency usage and shows which devices use each frequency. It gives more detail about nearby APs than scan, and an overview of station and AP counts per frequency. Takes the...
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/wifi/flat-snoop'
__all__ = ['flat_snoop']


@_command(__routeros_path__)
def flat_snoop(*args: _Any, filter_type: _Any = None, num: _Any = None, type: _Any = None, address: _Any = None, bss_address: _Any = None, ssid: _Any = None, frequency: _Any = None, beacon_interval: _Any = None, rate_mbps: _Any = None, basic_rates_mbps: _Any = None, supported_rates_mbps: _Any = None, signal: _Any = None, snr: _Any = None, noise: _Any = None, seen_frame_count: _Any = None, beacon_size: _Any = None, first_beacon: _Any = None, last_seen: _Any = None, country: _Any = None, erp_info: _Any = None, rsn_capab: _Any = None, group_data_cipher: _Any = None, group_mgmt_cipher: _Any = None, pairwise_ciphers: _Any = None, rsn_akms: _Any = None, pmkids: _Any = None, rsn: _Any = None, bss_on_time: _Any = None, sta_count: _Any = None, bss_count: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/wifi/flat-snoop``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, filter_type=filter_type, num=num, type=type, address=address, bss_address=bss_address, ssid=ssid, frequency=frequency, beacon_interval=beacon_interval, rate_mbps=rate_mbps, basic_rates_mbps=basic_rates_mbps, supported_rates_mbps=supported_rates_mbps, signal=signal, snr=snr, noise=noise, seen_frame_count=seen_frame_count, beacon_size=beacon_size, first_beacon=first_beacon, last_seen=last_seen, country=country, erp_info=erp_info, rsn_capab=rsn_capab, group_data_cipher=group_data_cipher, group_mgmt_cipher=group_mgmt_cipher, pairwise_ciphers=pairwise_ciphers, rsn_akms=rsn_akms, pmkids=pmkids, rsn=rsn, bss_on_time=bss_on_time, sta_count=sta_count, bss_count=bss_count, **kwargs)
