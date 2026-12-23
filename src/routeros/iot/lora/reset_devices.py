"""RouterOS CLI command ``/iot/lora/reset-devices``.

RouterOS command reference for /iot/lora/reset-devices.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'iot/lora/reset-devices'
__all__ = ['reset_devices']


@_command(__routeros_path__)
def reset_devices(*args: _Any, gateway_id: _Any = None, name: _Any = None, servers: _Any = None, tx_immediate_delay_us: _Any = None, channel_plan: _Any = None, antenna_gain: _Any = None, forward: _Any = None, network: _Any = None, lbt_enabled: _Any = None, listen_time: _Any = None, rssi_threshold: _Any = None, ftime_mode: _Any = None, spoof_gps: _Any = None, lat: _Any = None, long: _Any = None, alt: _Any = None, antenna: _Any = None, status: _Any = None, firmware_id: _Any = None, version: _Any = None, rx_packets: _Any = None, tx_packets: _Any = None, tx_toa: _Any = None, band: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/iot/lora/reset-devices``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, gateway_id=gateway_id, name=name, servers=servers, tx_immediate_delay_us=tx_immediate_delay_us, channel_plan=channel_plan, antenna_gain=antenna_gain, forward=forward, network=network, lbt_enabled=lbt_enabled, listen_time=listen_time, rssi_threshold=rssi_threshold, ftime_mode=ftime_mode, spoof_gps=spoof_gps, lat=lat, long=long, alt=alt, antenna=antenna, status=status, firmware_id=firmware_id, version=version, rx_packets=rx_packets, tx_packets=tx_packets, tx_toa=tx_toa, band=band, **kwargs)
