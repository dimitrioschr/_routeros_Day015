"""RouterOS CLI command ``/system/history/comment``.

Built-in ``comment`` verb for menu ``/system/history``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/history/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, redo: _Any = None, undo: _Any = None, action: _Any = None, by: _Any = None, policy: _Any = None, time: _Any = None, trace: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/history/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, redo=redo, undo=undo, action=action, by=by, policy=policy, time=time, trace=trace, **kwargs)
