"""RouterOS CLI command ``/system/backup/cloud/download-file``.

Downloads a backup from the cloud server: this device's backup by its number in the list (number=0), or any backup by its secret-download-key.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/backup/cloud/download-file'
__all__ = ['download_file']


@_command(__routeros_path__)
def download_file(*args: _Any, secret_download_key: _Any = None, action: _Any = None, dst_file: _Any = None, password: _Any = None, status: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/backup/cloud/download-file``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, secret_download_key=secret_download_key, action=action, dst_file=dst_file, password=password, status=status, **kwargs)
