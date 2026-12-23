"""RouterOS CLI command ``/system/ptp/port/disable``.

Built-in ``disable`` verb for menu ``/system/ptp/port``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/ptp/port/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, ptp: _Any = None, interface: _Any = None, role: _Any = None, announce_interval: _Any = None, sync_interval: _Any = None, delay_interval: _Any = None, pdelay_interval: _Any = None, vlan_id: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/ptp/port/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, ptp=ptp, interface=interface, role=role, announce_interval=announce_interval, sync_interval=sync_interval, delay_interval=delay_interval, pdelay_interval=pdelay_interval, vlan_id=vlan_id, **kwargs)
