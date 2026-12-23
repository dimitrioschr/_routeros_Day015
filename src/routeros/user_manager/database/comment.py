"""RouterOS CLI command ``/user-manager/database/comment``.

Built-in ``comment`` verb for menu ``/user-manager/database``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'user-manager/database/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, db_path: _Any = None, found_legacy_db_path: _Any = None, db_size: _Any = None, free_disk_space: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/user-manager/database/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, db_path=db_path, found_legacy_db_path=found_legacy_db_path, db_size=db_size, free_disk_space=free_disk_space, **kwargs)
