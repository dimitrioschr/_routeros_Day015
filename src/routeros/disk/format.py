"""RouterOS CLI command ``/disk/format``.

RouterOS command reference for /disk/format.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'disk/format'
__all__ = ['format']


@_command(__routeros_path__)
def format(*args: _Any, file_system: _Any = None, label: _Any = None, mbr_partition_table: _Any = None, output: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/disk/format``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, file_system=file_system, label=label, mbr_partition_table=mbr_partition_table, output=output, **kwargs)
