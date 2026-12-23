"""RouterOS CLI command ``/user-manager/database/load``.

Replaces the database with a saved one.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'user-manager/database/load'
__all__ = ['load']


@_command(__routeros_path__)
def load(*args: _Any, name: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/user-manager/database/load``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, **kwargs)
