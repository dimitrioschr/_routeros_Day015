"""RouterOS CLI command ``/ip/kid-control/device/reset-counters``.

Sets the bytes-down and bytes-up counters of the selected devices back to zero. See Kid Control.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/kid-control/device/reset-counters'
__all__ = ['reset_counters']


@_command(__routeros_path__)
def reset_counters(*args: _Any, all: _Any = None, static: _Any = None, dynamic: _Any = None, name: _Any = None, mac_address: _Any = None, user: _Any = None, ip_address: _Any = None, activity: _Any = None, rate_down: _Any = None, rate_up: _Any = None, bytes_down: _Any = None, bytes_up: _Any = None, idle_time: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/kid-control/device/reset-counters``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, all=all, static=static, dynamic=dynamic, name=name, mac_address=mac_address, user=user, ip_address=ip_address, activity=activity, rate_down=rate_down, rate_up=rate_up, bytes_down=bytes_down, bytes_up=bytes_up, idle_time=idle_time, **kwargs)
