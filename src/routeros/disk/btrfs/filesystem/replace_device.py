"""RouterOS CLI command ``/disk/btrfs/filesystem/replace-device``.

RouterOS command reference for /disk/btrfs/filesystem/replace-device.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'disk/btrfs/filesystem/replace-device'
__all__ = ['replace_device']


@_command(__routeros_path__)
def replace_device(*args: _Any, device_to_remove: _Any = None, device_to_remove_id: _Any = None, device_to_add: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/disk/btrfs/filesystem/replace-device``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, device_to_remove=device_to_remove, device_to_remove_id=device_to_remove_id, device_to_add=device_to_add, **kwargs)
