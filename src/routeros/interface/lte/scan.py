"""RouterOS CLI command ``/interface/lte/scan``.

RouterOS command reference for /interface/lte/scan.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/lte/scan'
__all__ = ['scan']


@_command(__routeros_path__)
def scan(*args: _Any, operator: _Any = None, mcc_mnc: _Any = None, access_technology: _Any = None, rssi: _Any = None, rsrp: _Any = None, rsrq: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/lte/scan``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, operator=operator, mcc_mnc=mcc_mnc, access_technology=access_technology, rssi=rssi, rsrp=rsrp, rsrq=rsrq, **kwargs)
