"""RouterOS CLI command ``/dude/import-db``.

RouterOS command reference for /dude/import-db.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'dude/import-db'
__all__ = ['import_db']


@_command(__routeros_path__)
def import_db(*args: _Any, backup_file: _Any = None, status: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/dude/import-db``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, backup_file=backup_file, status=status, **kwargs)
