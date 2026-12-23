"""RouterOS CLI command ``/system/serial-terminal``.

RouterOS command reference for /system/serial-terminal.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/serial-terminal'
__all__ = ['serial_terminal']


@_command(__routeros_path__)
def serial_terminal(*args: _Any, port: _Any = None, channel: _Any = None, write: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/serial-terminal``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, port=port, channel=channel, write=write, **kwargs)
