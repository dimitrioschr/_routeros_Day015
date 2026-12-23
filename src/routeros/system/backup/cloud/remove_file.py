"""RouterOS CLI command ``/system/backup/cloud/remove-file``.

Deletes the backup from the cloud server and frees the slot of this device. Give the backup by its number in the list, for example remove-file number=0.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/backup/cloud/remove-file'
__all__ = ['remove_file']


@_command(__routeros_path__)
def remove_file(*args: _Any, status: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/backup/cloud/remove-file``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, status=status, **kwargs)
