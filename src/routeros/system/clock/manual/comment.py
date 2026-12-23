"""RouterOS CLI command ``/system/clock/manual/comment``.

Built-in ``comment`` verb for menu ``/system/clock/manual``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/clock/manual/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, time_zone: _Any = None, dst_delta: _Any = None, dst_start: _Any = None, dst_end: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/clock/manual/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, time_zone=time_zone, dst_delta=dst_delta, dst_start=dst_start, dst_end=dst_end, **kwargs)
