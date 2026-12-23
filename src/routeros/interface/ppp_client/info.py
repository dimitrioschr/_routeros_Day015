"""RouterOS CLI command ``/interface/ppp-client/info``.

RouterOS command reference for /interface/ppp-client/info.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/ppp-client/info'
__all__ = ['info']


@_command(__routeros_path__)
def info(*args: _Any, user_command: _Any = None, modem_status: _Any = None, pin_status: _Any = None, functionality: _Any = None, manufacturer: _Any = None, model: _Any = None, revision: _Any = None, serial_number: _Any = None, current_operator: _Any = None, phy_cellid: _Any = None, current_cellid: _Any = None, access_technology: _Any = None, imsi: _Any = None, iccid: _Any = None, signal_strength: _Any = None, frame_error_rate: _Any = None, rsrp: _Any = None, rsrq: _Any = None, sinr: _Any = None, earfcn: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/ppp-client/info``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, user_command=user_command, modem_status=modem_status, pin_status=pin_status, functionality=functionality, manufacturer=manufacturer, model=model, revision=revision, serial_number=serial_number, current_operator=current_operator, phy_cellid=phy_cellid, current_cellid=current_cellid, access_technology=access_technology, imsi=imsi, iccid=iccid, signal_strength=signal_strength, frame_error_rate=frame_error_rate, rsrp=rsrp, rsrq=rsrq, sinr=sinr, earfcn=earfcn, **kwargs)
