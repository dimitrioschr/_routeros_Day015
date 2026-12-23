"""RouterOS CLI command ``/system/ups/monitor``.

RouterOS command reference for /system/ups/monitor.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/ups/monitor'
__all__ = ['monitor']


@_command(__routeros_path__)
def monitor(*args: _Any, on_line: _Any = None, on_battery: _Any = None, transfer_cause: _Any = None, rtc_running: _Any = None, runtime_left: _Any = None, offline_after: _Any = None, battery_charge: _Any = None, battery_voltage: _Any = None, line_voltage: _Any = None, output_voltage: _Any = None, load: _Any = None, temperature: _Any = None, frequency: _Any = None, replace_battery: _Any = None, smart_boost: _Any = None, smart_trim: _Any = None, overload: _Any = None, low_battery: _Any = None, self_test: _Any = None, hid_self_test: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/ups/monitor``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, on_line=on_line, on_battery=on_battery, transfer_cause=transfer_cause, rtc_running=rtc_running, runtime_left=runtime_left, offline_after=offline_after, battery_charge=battery_charge, battery_voltage=battery_voltage, line_voltage=line_voltage, output_voltage=output_voltage, load=load, temperature=temperature, frequency=frequency, replace_battery=replace_battery, smart_boost=smart_boost, smart_trim=smart_trim, overload=overload, low_battery=low_battery, self_test=self_test, hid_self_test=hid_self_test, **kwargs)
