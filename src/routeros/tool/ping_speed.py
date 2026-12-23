"""RouterOS CLI command ``/tool/ping-speed``.

RouterOS command reference for /tool/ping-speed.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'tool/ping-speed'
__all__ = ['ping_speed']


@_command(__routeros_path__)
def ping_speed(*args: _Any, address: _Any = None, first_ping_size: _Any = None, second_ping_size: _Any = None, time_between_pings: _Any = None, current: _Any = None, average: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/tool/ping-speed``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, address=address, first_ping_size=first_ping_size, second_ping_size=second_ping_size, time_between_pings=time_between_pings, current=current, average=average, **kwargs)
