"""RouterOS CLI command ``/interface/ethernet/poe/monitor``.

RouterOS command reference for /interface/ethernet/poe/monitor.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/ethernet/poe/monitor'
__all__ = ['monitor']


@_command(__routeros_path__)
def monitor(*args: _Any, name: _Any = None, port_type: _Any = None, poe_out: _Any = None, poe_voltage: _Any = None, poe_out_status: _Any = None, poe_out_voltage: _Any = None, poe_out_current: _Any = None, poe_out_power: _Any = None, poe_out_power_pair: _Any = None, power_cycle_host_alive: _Any = None, power_cycle_after: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/ethernet/poe/monitor``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, port_type=port_type, poe_out=poe_out, poe_voltage=poe_voltage, poe_out_status=poe_out_status, poe_out_voltage=poe_out_voltage, poe_out_current=poe_out_current, poe_out_power=poe_out_power, poe_out_power_pair=poe_out_power_pair, power_cycle_host_alive=power_cycle_host_alive, power_cycle_after=power_cycle_after, **kwargs)
