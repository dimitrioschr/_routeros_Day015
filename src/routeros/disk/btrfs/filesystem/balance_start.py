"""RouterOS CLI command ``/disk/btrfs/filesystem/balance-start``.

RouterOS command reference for /disk/btrfs/filesystem/balance-start.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'disk/btrfs/filesystem/balance-start'
__all__ = ['balance_start']


@_command(__routeros_path__)
def balance_start(*args: _Any, data_profile: _Any = None, metadata_profile: _Any = None, system_profile: _Any = None, data_usage: _Any = None, metadata_usage: _Any = None, system_usage: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/disk/btrfs/filesystem/balance-start``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, data_profile=data_profile, metadata_profile=metadata_profile, system_profile=system_profile, data_usage=data_usage, metadata_usage=metadata_usage, system_usage=system_usage, **kwargs)
