"""RouterOS CLI command ``/dude/vacuum-db``.

RouterOS command reference for /dude/vacuum-db.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'dude/vacuum-db'
__all__ = ['vacuum_db']


@_command(__routeros_path__)
def vacuum_db(*args: _Any, status: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/dude/vacuum-db``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, status=status, **kwargs)
