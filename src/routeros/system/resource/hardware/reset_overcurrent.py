"""RouterOS CLI command ``/system/resource/hardware/reset-overcurrent``.

RouterOS command reference for /system/resource/hardware/reset-overcurrent.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/resource/hardware/reset-overcurrent'
__all__ = ['reset_overcurrent']


@_command(__routeros_path__)
def reset_overcurrent(*args: _Any, device_name: _Any = None, location: _Any = None, parent: _Any = None, type: _Any = None, vendor: _Any = None, name: _Any = None, category: _Any = None, serial_number: _Any = None, vendor_id: _Any = None, device_id: _Any = None, speed: _Any = None, ports: _Any = None, usb_version: _Any = None, manufacturer_reported_max_power: _Any = None, overcurrent: _Any = None, irq: _Any = None, memory: _Any = None, io: _Any = None, owner: _Any = None, device_path: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/resource/hardware/reset-overcurrent``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, device_name=device_name, location=location, parent=parent, type=type, vendor=vendor, name=name, category=category, serial_number=serial_number, vendor_id=vendor_id, device_id=device_id, speed=speed, ports=ports, usb_version=usb_version, manufacturer_reported_max_power=manufacturer_reported_max_power, overcurrent=overcurrent, irq=irq, memory=memory, io=io, owner=owner, device_path=device_path, **kwargs)
