"""RouterOS CLI command ``/system/backup/cloud/upload-file``.

Uploads an AES-encrypted backup to this device's slot on the cloud server. When the slot is used, the upload fails with Server error: All slots used. Delete file to free up space., unless replace names the stored backup.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/backup/cloud/upload-file'
__all__ = ['upload_file']


@_command(__routeros_path__)
def upload_file(*args: _Any, action: _Any = None, name: _Any = None, replace: _Any = None, src_file: _Any = None, password: _Any = None, status: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/backup/cloud/upload-file``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, action=action, name=name, replace=replace, src_file=src_file, password=password, status=status, **kwargs)
