"""RouterOS CLI command ``/system/ptp/monitor``.

RouterOS command reference for /system/ptp/monitor.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/ptp/monitor'
__all__ = ['monitor']


@_command(__routeros_path__)
def monitor(*args: _Any, name: _Any = None, clock_id: _Any = None, priority1: _Any = None, priority2: _Any = None, i_am_gm: _Any = None, gm_clock_id: _Any = None, gm_priority1: _Any = None, gm_priority2: _Any = None, master_clock_id: _Any = None, slave_port: _Any = None, freq_drift: _Any = None, offset: _Any = None, slave_port_delay: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/ptp/monitor``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, clock_id=clock_id, priority1=priority1, priority2=priority2, i_am_gm=i_am_gm, gm_clock_id=gm_clock_id, gm_priority1=gm_priority1, gm_priority2=gm_priority2, master_clock_id=master_clock_id, slave_port=slave_port, freq_drift=freq_drift, offset=offset, slave_port_delay=slave_port_delay, **kwargs)
