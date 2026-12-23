"""RouterOS CLI command ``/iot/bluetooth/scanners/advertisements/disable``.

Built-in ``disable`` verb for menu ``/iot/bluetooth/scanners/advertisements``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'iot/bluetooth/scanners/advertisements/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, device: _Any = None, pdu_type: _Any = None, time: _Any = None, epoch: _Any = None, address_type: _Any = None, address: _Any = None, rssi: _Any = None, length: _Any = None, data: _Any = None, phy: _Any = None, phy_secondary: _Any = None, legacy: _Any = None, filter_comment: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/iot/bluetooth/scanners/advertisements/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, device=device, pdu_type=pdu_type, time=time, epoch=epoch, address_type=address_type, address=address, rssi=rssi, length=length, data=data, phy=phy, phy_secondary=phy_secondary, legacy=legacy, filter_comment=filter_comment, **kwargs)
