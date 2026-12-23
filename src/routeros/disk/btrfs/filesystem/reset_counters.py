"""RouterOS CLI command ``/disk/btrfs/filesystem/reset-counters``.

RouterOS command reference for /disk/btrfs/filesystem/reset-counters.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'disk/btrfs/filesystem/reset-counters'
__all__ = ['reset_counters']


@_command(__routeros_path__)
def reset_counters(*args: _Any, label: _Any = None, default_subvolume: _Any = None, uuid: _Any = None, total_devs: _Any = None, dev_ids: _Any = None, devs: _Any = None, spaces: _Any = None, balance_status: _Any = None, replace_status: _Any = None, scrub_status: _Any = None, write_errors: _Any = None, read_errors: _Any = None, flush_errors: _Any = None, corruption_errors: _Any = None, generation_errors: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/disk/btrfs/filesystem/reset-counters``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, label=label, default_subvolume=default_subvolume, uuid=uuid, total_devs=total_devs, dev_ids=dev_ids, devs=devs, spaces=spaces, balance_status=balance_status, replace_status=replace_status, scrub_status=scrub_status, write_errors=write_errors, read_errors=read_errors, flush_errors=flush_errors, corruption_errors=corruption_errors, generation_errors=generation_errors, **kwargs)
