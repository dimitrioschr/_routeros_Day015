"""RouterOS CLI command ``/interface/bonding/monitor``.

Command is used to monitor the bonding interface and bonding ports.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/bonding/monitor'
__all__ = ['monitor']


@_command(__routeros_path__)
def monitor(*args: _Any, mode: _Any = None, active_ports: _Any = None, inactive_ports: _Any = None, lacp_system_id: _Any = None, lacp_system_priority: _Any = None, lacp_partner_system_id: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/bonding/monitor``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, mode=mode, active_ports=active_ports, inactive_ports=inactive_ports, lacp_system_id=lacp_system_id, lacp_system_priority=lacp_system_priority, lacp_partner_system_id=lacp_partner_system_id, **kwargs)
