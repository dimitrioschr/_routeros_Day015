"""RouterOS CLI command ``/iot/bluetooth/peripheral-devices/disable``.

Built-in ``disable`` verb for menu ``/iot/bluetooth/peripheral-devices``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'iot/bluetooth/peripheral-devices/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, address_type: _Any = None, address: _Any = None, name: _Any = None, persist: _Any = None, mtik_key: _Any = None, rssi: _Any = None, last_data: _Any = None, last_seen: _Any = None, beacon_types: _Any = None, mtik_version: _Any = None, mtik_encrypted: _Any = None, mtik_acc_x: _Any = None, mtik_acc_y: _Any = None, mtik_acc_z: _Any = None, mtik_temperature: _Any = None, mtik_battery: _Any = None, mtik_uptime: _Any = None, mtik_flags: _Any = None, ibeacon_uuid: _Any = None, ibeacon_major: _Any = None, ibeacon_minor: _Any = None, ibeacon_rssi_at_1m: _Any = None, eddy_rssi_at_1m: _Any = None, eddy_namespace: _Any = None, eddy_instance: _Any = None, eddy_version: _Any = None, eddy_battery_voltage: _Any = None, eddy_temperature: _Any = None, eddy_packet_count: _Any = None, eddy_uptime: _Any = None, eddy_tx_power: _Any = None, eddy_eid: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/iot/bluetooth/peripheral-devices/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, address_type=address_type, address=address, name=name, persist=persist, mtik_key=mtik_key, rssi=rssi, last_data=last_data, last_seen=last_seen, beacon_types=beacon_types, mtik_version=mtik_version, mtik_encrypted=mtik_encrypted, mtik_acc_x=mtik_acc_x, mtik_acc_y=mtik_acc_y, mtik_acc_z=mtik_acc_z, mtik_temperature=mtik_temperature, mtik_battery=mtik_battery, mtik_uptime=mtik_uptime, mtik_flags=mtik_flags, ibeacon_uuid=ibeacon_uuid, ibeacon_major=ibeacon_major, ibeacon_minor=ibeacon_minor, ibeacon_rssi_at_1m=ibeacon_rssi_at_1m, eddy_rssi_at_1m=eddy_rssi_at_1m, eddy_namespace=eddy_namespace, eddy_instance=eddy_instance, eddy_version=eddy_version, eddy_battery_voltage=eddy_battery_voltage, eddy_temperature=eddy_temperature, eddy_packet_count=eddy_packet_count, eddy_uptime=eddy_uptime, eddy_tx_power=eddy_tx_power, eddy_eid=eddy_eid, **kwargs)
