"""RouterOS CLI command ``/disk/btrfs/filesystem/remove-device``.

RouterOS command reference for /disk/btrfs/filesystem/remove-device.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'disk/btrfs/filesystem/remove-device'
__all__ = ['remove_device']


@_command(__routeros_path__)
def remove_device(*args: _Any, device: _Any = None, device_id: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/disk/btrfs/filesystem/remove-device``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, device=device, device_id=device_id, **kwargs)
