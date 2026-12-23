"""RouterOS CLI command ``/interface/ethernet/poe/settings/disable``.

Built-in ``disable`` verb for menu ``/interface/ethernet/poe/settings``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/ethernet/poe/settings/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, ether1_poe_in_long_cable: _Any = None, psu_max_power: _Any = None, psu1_max_power: _Any = None, psu2_max_power: _Any = None, jack_max_power: _Any = None, jack1_max_power: _Any = None, jack2_max_power: _Any = None, _2pin_max_power: _Any = None, _2pin1_max_power: _Any = None, _2pin2_max_power: _Any = None, poe_in_max_power: _Any = None, version: _Any = None, routerboard_max_self_power: _Any = None, routerboard_max_total_power: _Any = None, poe_out_limit_power: _Any = None, psu_poe_out_max_power: _Any = None, psu1_poe_out_max_power: _Any = None, psu2_poe_out_max_power: _Any = None, jack_poe_out_max_power: _Any = None, jack1_poe_out_max_power: _Any = None, jack2_poe_out_max_power: _Any = None, _2pin_poe_out_max_power: _Any = None, _2pin1_poe_out_max_power: _Any = None, _2pin2_poe_out_max_power: _Any = None, poe_in_poe_out_max_power: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/ethernet/poe/settings/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, ether1_poe_in_long_cable=ether1_poe_in_long_cable, psu_max_power=psu_max_power, psu1_max_power=psu1_max_power, psu2_max_power=psu2_max_power, jack_max_power=jack_max_power, jack1_max_power=jack1_max_power, jack2_max_power=jack2_max_power, _2pin_max_power=_2pin_max_power, _2pin1_max_power=_2pin1_max_power, _2pin2_max_power=_2pin2_max_power, poe_in_max_power=poe_in_max_power, version=version, routerboard_max_self_power=routerboard_max_self_power, routerboard_max_total_power=routerboard_max_total_power, poe_out_limit_power=poe_out_limit_power, psu_poe_out_max_power=psu_poe_out_max_power, psu1_poe_out_max_power=psu1_poe_out_max_power, psu2_poe_out_max_power=psu2_poe_out_max_power, jack_poe_out_max_power=jack_poe_out_max_power, jack1_poe_out_max_power=jack1_poe_out_max_power, jack2_poe_out_max_power=jack2_poe_out_max_power, _2pin_poe_out_max_power=_2pin_poe_out_max_power, _2pin1_poe_out_max_power=_2pin1_poe_out_max_power, _2pin2_poe_out_max_power=_2pin2_poe_out_max_power, poe_in_poe_out_max_power=poe_in_poe_out_max_power, **kwargs)
