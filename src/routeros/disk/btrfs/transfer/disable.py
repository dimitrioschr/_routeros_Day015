"""RouterOS CLI command ``/disk/btrfs/transfer/disable``.

Built-in ``disable`` verb for menu ``/disk/btrfs/transfer``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'disk/btrfs/transfer/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, type: _Any = None, fs: _Any = None, send_parent: _Any = None, send_subvolumes: _Any = None, file: _Any = None, ssh_address: _Any = None, ssh_receive_mount: _Any = None, ssh_port: _Any = None, ssh_user: _Any = None, bytes: _Any = None, status: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/disk/btrfs/transfer/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, type=type, fs=fs, send_parent=send_parent, send_subvolumes=send_subvolumes, file=file, ssh_address=ssh_address, ssh_receive_mount=ssh_receive_mount, ssh_port=ssh_port, ssh_user=ssh_user, bytes=bytes, status=status, **kwargs)
