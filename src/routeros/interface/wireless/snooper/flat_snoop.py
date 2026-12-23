"""RouterOS CLI command ``/interface/wireless/snooper/flat-snoop``.

RouterOS command reference for /interface/wireless/snooper/flat-snoop.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/wireless/snooper/flat-snoop'
__all__ = ['flat_snoop']


@_command(__routeros_path__)
def flat_snoop(*args: _Any, interface: _Any = None, type: _Any = None, channel: _Any = None, use: _Any = None, bitrate: _Any = None, frequency_network_count: _Any = None, noise_floor: _Any = None, frequency_station_count: _Any = None, active: _Any = None, frequency_known: _Any = None, beacon_seen: _Any = None, address: _Any = None, network_ssid: _Any = None, beacon_hides_ssid: _Any = None, beacon_interval: _Any = None, beacon_rate: _Any = None, last_beacon: _Any = None, beacon_strength: _Any = None, signal_to_noise: _Any = None, ssid_source: _Any = None, supported_rates: _Any = None, basic_rates: _Any = None, network_capabilities: _Any = None, mt_network: _Any = None, mt_info: _Any = None, mt_name: _Any = None, mt_routeros_version: _Any = None, mt_mru: _Any = None, mt_framing_mode: _Any = None, network_station_count: _Any = None, use_of_freq: _Any = None, use_of_traffic: _Any = None, freq_source: _Any = None, last_seen: _Any = None, signal_strength: _Any = None, network_source: _Any = None, seen_wep: _Any = None, station_rates: _Any = None, station_capabilities: _Any = None, mt_station: _Any = None, assoc_capabilities: _Any = None, assoc_id: _Any = None, assoc_mt_info: _Any = None, assoc_mt_ap_tx_limit: _Any = None, assoc_mt_client_tx_limit: _Any = None, assoc_mt_framing_mode: _Any = None, assoc_mt_framing_limit: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/wireless/snooper/flat-snoop``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, interface=interface, type=type, channel=channel, use=use, bitrate=bitrate, frequency_network_count=frequency_network_count, noise_floor=noise_floor, frequency_station_count=frequency_station_count, active=active, frequency_known=frequency_known, beacon_seen=beacon_seen, address=address, network_ssid=network_ssid, beacon_hides_ssid=beacon_hides_ssid, beacon_interval=beacon_interval, beacon_rate=beacon_rate, last_beacon=last_beacon, beacon_strength=beacon_strength, signal_to_noise=signal_to_noise, ssid_source=ssid_source, supported_rates=supported_rates, basic_rates=basic_rates, network_capabilities=network_capabilities, mt_network=mt_network, mt_info=mt_info, mt_name=mt_name, mt_routeros_version=mt_routeros_version, mt_mru=mt_mru, mt_framing_mode=mt_framing_mode, network_station_count=network_station_count, use_of_freq=use_of_freq, use_of_traffic=use_of_traffic, freq_source=freq_source, last_seen=last_seen, signal_strength=signal_strength, network_source=network_source, seen_wep=seen_wep, station_rates=station_rates, station_capabilities=station_capabilities, mt_station=mt_station, assoc_capabilities=assoc_capabilities, assoc_id=assoc_id, assoc_mt_info=assoc_mt_info, assoc_mt_ap_tx_limit=assoc_mt_ap_tx_limit, assoc_mt_client_tx_limit=assoc_mt_client_tx_limit, assoc_mt_framing_mode=assoc_mt_framing_mode, assoc_mt_framing_limit=assoc_mt_framing_limit, **kwargs)
