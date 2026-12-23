"""RouterOS CLI command ``/system/console/screen/disable``.

Built-in ``disable`` verb for menu ``/system/console/screen``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/console/screen/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, line_count: _Any = None, blank_interval: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/console/screen/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, line_count=line_count, blank_interval=blank_interval, **kwargs)
