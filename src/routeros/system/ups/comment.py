"""RouterOS CLI command ``/system/ups/comment``.

Built-in ``comment`` verb for menu ``/system/ups``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/ups/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, name: _Any = None, port: _Any = None, offline_time: _Any = None, min_runtime: _Any = None, alarm_setting: _Any = None, check_capabilities: _Any = None, model: _Any = None, version: _Any = None, serial: _Any = None, manufacture_date: _Any = None, load: _Any = None, on_line: _Any = None, nominal_battery_voltage: _Any = None, offline_after: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/ups/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, port=port, offline_time=offline_time, min_runtime=min_runtime, alarm_setting=alarm_setting, check_capabilities=check_capabilities, model=model, version=version, serial=serial, manufacture_date=manufacture_date, load=load, on_line=on_line, nominal_battery_voltage=nominal_battery_voltage, offline_after=offline_after, **kwargs)
