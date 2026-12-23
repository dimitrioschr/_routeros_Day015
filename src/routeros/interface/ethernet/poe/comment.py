"""RouterOS CLI command ``/interface/ethernet/poe/comment``.

Built-in ``comment`` verb for menu ``/interface/ethernet/poe``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/ethernet/poe/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, name: _Any = None, poe_out: _Any = None, poe_voltage: _Any = None, poe_priority: _Any = None, power_cycle_ping_enabled: _Any = None, power_cycle_ping_address: _Any = None, power_cycle_ping_timeout: _Any = None, power_cycle_interval: _Any = None, port_type: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/ethernet/poe/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, poe_out=poe_out, poe_voltage=poe_voltage, poe_priority=poe_priority, power_cycle_ping_enabled=power_cycle_ping_enabled, power_cycle_ping_address=power_cycle_ping_address, power_cycle_ping_timeout=power_cycle_ping_timeout, power_cycle_interval=power_cycle_interval, port_type=port_type, **kwargs)
