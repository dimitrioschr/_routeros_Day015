"""RouterOS CLI command ``/system/health/settings/detect-fans``.

Detects the fans connected to the device, for example after installing or replacing a fan.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/health/settings/detect-fans'
__all__ = ['detect_fans']


@_command(__routeros_path__)
def detect_fans(*args: _Any, fan_full_speed_temp: _Any = None, fan_target_temp: _Any = None, fan_min_speed_percent: _Any = None, fan_control_interval: _Any = None, fan_mode: _Any = None, use_fan: _Any = None, use_fan2: _Any = None, fan_switch: _Any = None, fan_on_threshold: _Any = None, cpu_overtemp_check: _Any = None, cpu_overtemp_threshold: _Any = None, cpu_overtemp_startup_delay: _Any = None, active_fan: _Any = None, active_fan2: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/health/settings/detect-fans``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, fan_full_speed_temp=fan_full_speed_temp, fan_target_temp=fan_target_temp, fan_min_speed_percent=fan_min_speed_percent, fan_control_interval=fan_control_interval, fan_mode=fan_mode, use_fan=use_fan, use_fan2=use_fan2, fan_switch=fan_switch, fan_on_threshold=fan_on_threshold, cpu_overtemp_check=cpu_overtemp_check, cpu_overtemp_threshold=cpu_overtemp_threshold, cpu_overtemp_startup_delay=cpu_overtemp_startup_delay, active_fan=active_fan, active_fan2=active_fan2, **kwargs)
