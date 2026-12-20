"""RouterOS CLI command ``/disk/btrfs/filesystem/remove-device``.

RouterOS command reference for /disk/btrfs/filesystem/remove-device.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'disk/btrfs/filesystem/remove-device'
__all__ = ['remove_device']


def remove_device(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/disk/btrfs/filesystem/remove-device``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
