"""RouterOS CLI command ``/file/sync/comment``.

Built-in ``comment`` verb for menu ``/file/sync``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'file/sync/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, remote_address: _Any = None, mode: _Any = None, local_path: _Any = None, remote_path: _Any = None, user: _Any = None, password: _Any = None, status: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/file/sync/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, remote_address=remote_address, mode=mode, local_path=local_path, remote_path=remote_path, user=user, password=password, status=status, **kwargs)
