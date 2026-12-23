"""RouterOS CLI command ``/iot/bluetooth/decode-ad``.

RouterOS command reference for /iot/bluetooth/decode-ad.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'iot/bluetooth/decode-ad'
__all__ = ['decode_ad']


@_command(__routeros_path__)
def decode_ad(*args: _Any, data: _Any = None, key: _Any = None, type: _Any = None, version: _Any = None, encrypted: _Any = None, acc_x: _Any = None, acc_y: _Any = None, acc_z: _Any = None, temperature: _Any = None, uptime: _Any = None, flags: _Any = None, battery: _Any = None, uuid: _Any = None, major: _Any = None, minor: _Any = None, rssi_at_1m: _Any = None, namespace: _Any = None, instance: _Any = None, battery_voltage: _Any = None, packet_count: _Any = None, tx_power: _Any = None, eid: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/iot/bluetooth/decode-ad``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, data=data, key=key, type=type, version=version, encrypted=encrypted, acc_x=acc_x, acc_y=acc_y, acc_z=acc_z, temperature=temperature, uptime=uptime, flags=flags, battery=battery, uuid=uuid, major=major, minor=minor, rssi_at_1m=rssi_at_1m, namespace=namespace, instance=instance, battery_voltage=battery_voltage, packet_count=packet_count, tx_power=tx_power, eid=eid, **kwargs)
