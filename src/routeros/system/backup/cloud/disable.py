"""RouterOS CLI command ``/system/backup/cloud/disable``.

Built-in ``disable`` verb for menu ``/system/backup/cloud``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/backup/cloud/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, name: _Any = None, size: _Any = None, ros_version: _Any = None, date: _Any = None, status: _Any = None, secret_download_key: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/backup/cloud/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, size=size, ros_version=ros_version, date=date, status=status, secret_download_key=secret_download_key, **kwargs)
