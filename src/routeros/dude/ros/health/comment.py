"""RouterOS CLI command ``/dude/ros/health/comment``.

Built-in ``comment`` verb for menu ``/dude/ros/health``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'dude/ros/health/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, device: _Any = None, fan_mode: _Any = None, use_fan: _Any = None, use_fan2: _Any = None, fan_switch: _Any = None, fan_on_threshold: _Any = None, cpu_overtemp_check: _Any = None, cpu_overtemp_threshold: _Any = None, cpu_overtemp_startup_delay: _Any = None, psu1_state: _Any = None, psu2_state: _Any = None, active_fan: _Any = None, active_fan2: _Any = None, voltage: _Any = None, battery: _Any = None, current: _Any = None, fan_speed: _Any = None, fan_speed2: _Any = None, temperature: _Any = None, cpu_temperature: _Any = None, power_consumption: _Any = None, board_temperature1: _Any = None, board_temperature2: _Any = None, board_temperature3: _Any = None, psu1_voltage: _Any = None, psu2_voltage: _Any = None, psu1_current: _Any = None, psu2_current: _Any = None, fan1_speed: _Any = None, fan2_speed: _Any = None, fan3_speed: _Any = None, fan4_speed: _Any = None, fan5_speed: _Any = None, fan6_speed: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/dude/ros/health/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, device=device, fan_mode=fan_mode, use_fan=use_fan, use_fan2=use_fan2, fan_switch=fan_switch, fan_on_threshold=fan_on_threshold, cpu_overtemp_check=cpu_overtemp_check, cpu_overtemp_threshold=cpu_overtemp_threshold, cpu_overtemp_startup_delay=cpu_overtemp_startup_delay, psu1_state=psu1_state, psu2_state=psu2_state, active_fan=active_fan, active_fan2=active_fan2, voltage=voltage, battery=battery, current=current, fan_speed=fan_speed, fan_speed2=fan_speed2, temperature=temperature, cpu_temperature=cpu_temperature, power_consumption=power_consumption, board_temperature1=board_temperature1, board_temperature2=board_temperature2, board_temperature3=board_temperature3, psu1_voltage=psu1_voltage, psu2_voltage=psu2_voltage, psu1_current=psu1_current, psu2_current=psu2_current, fan1_speed=fan1_speed, fan2_speed=fan2_speed, fan3_speed=fan3_speed, fan4_speed=fan4_speed, fan5_speed=fan5_speed, fan6_speed=fan6_speed, **kwargs)
