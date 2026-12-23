"""RouterOS CLI command ``/task/comment``.

Built-in ``comment`` verb for menu ``/task``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'task/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, task_id: _Any = None, user: _Any = None, name: _Any = None, source: _Any = None, file_name: _Any = None, save_interval: _Any = None, append: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/task/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, task_id=task_id, user=user, name=name, source=source, file_name=file_name, save_interval=save_interval, append=append, **kwargs)
