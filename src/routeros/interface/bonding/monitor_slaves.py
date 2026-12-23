"""RouterOS CLI command ``/interface/bonding/monitor-slaves``.

Command is used to monitor individual bonding ports.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/bonding/monitor-slaves'
__all__ = ['monitor_slaves']


@_command(__routeros_path__)
def monitor_slaves(*args: _Any, bond: _Any = None, once: _Any = None, port: _Any = None, key: _Any = None, flags: _Any = None, partner_sys_id: _Any = None, partner_sys_priority: _Any = None, partner_key: _Any = None, partner_flags: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/bonding/monitor-slaves``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, bond=bond, once=once, port=port, key=key, flags=flags, partner_sys_id=partner_sys_id, partner_sys_priority=partner_sys_priority, partner_key=partner_key, partner_flags=partner_flags, **kwargs)
