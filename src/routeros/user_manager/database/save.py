"""RouterOS CLI command ``/user-manager/database/save``.

Saves the database to a .umb file.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'user-manager/database/save'
__all__ = ['save']


@_command(__routeros_path__)
def save(*args: _Any, name: _Any = None, overwrite: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/user-manager/database/save``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, overwrite=overwrite, **kwargs)
