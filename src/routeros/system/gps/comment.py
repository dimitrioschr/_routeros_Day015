"""RouterOS CLI command ``/system/gps/comment``.

Built-in ``comment`` verb for menu ``/system/gps``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/gps/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, enabled: _Any = None, port: _Any = None, channel: _Any = None, init_channel: _Any = None, init_string: _Any = None, set_system_time: _Any = None, coordinate_format: _Any = None, gps_antenna_select: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/gps/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, enabled=enabled, port=port, channel=channel, init_channel=init_channel, init_string=init_string, set_system_time=set_system_time, coordinate_format=coordinate_format, gps_antenna_select=gps_antenna_select, **kwargs)
