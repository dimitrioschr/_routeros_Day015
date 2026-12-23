"""RouterOS CLI command ``/system/clock/disable``.

Built-in ``disable`` verb for menu ``/system/clock``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/clock/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, time: _Any = None, date: _Any = None, time_zone_autodetect: _Any = None, time_zone_name: _Any = None, gmt_offset: _Any = None, dst_active: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/clock/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, time=time, date=date, time_zone_autodetect=time_zone_autodetect, time_zone_name=time_zone_name, gmt_offset=gmt_offset, dst_active=dst_active, **kwargs)
