"""RouterOS CLI command ``/interface/lte/cell-monitor``.

RouterOS command reference for /interface/lte/cell-monitor.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/lte/cell-monitor'
__all__ = ['cell_monitor']


@_command(__routeros_path__)
def cell_monitor(*args: _Any, max_age: _Any = None, phy_cellid: _Any = None, band: _Any = None, psc: _Any = None, earfcn: _Any = None, rsrp: _Any = None, rsrq: _Any = None, rssi: _Any = None, sinr: _Any = None, rscp: _Any = None, age: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/lte/cell-monitor``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, max_age=max_age, phy_cellid=phy_cellid, band=band, psc=psc, earfcn=earfcn, rsrp=rsrp, rsrq=rsrq, rssi=rssi, sinr=sinr, rscp=rscp, age=age, **kwargs)
