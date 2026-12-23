"""RouterOS CLI command ``/system/gps/disable``.

Built-in ``disable`` verb for menu ``/system/gps``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/gps/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, enabled: _Any = None, port: _Any = None, channel: _Any = None, init_channel: _Any = None, init_string: _Any = None, set_system_time: _Any = None, coordinate_format: _Any = None, gps_antenna_select: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/gps/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, enabled=enabled, port=port, channel=channel, init_channel=init_channel, init_string=init_string, set_system_time=set_system_time, coordinate_format=coordinate_format, gps_antenna_select=gps_antenna_select, **kwargs)
