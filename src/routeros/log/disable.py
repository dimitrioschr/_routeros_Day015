"""RouterOS CLI command ``/log/disable``.

Built-in ``disable`` verb for menu ``/log``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'log/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, buffer: _Any = None, time: _Any = None, topics: _Any = None, message: _Any = None, extra_info: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/log/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, buffer=buffer, time=time, topics=topics, message=message, extra_info=extra_info, **kwargs)
