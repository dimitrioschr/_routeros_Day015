"""RouterOS CLI command ``/partitions/restore-config-from``.

RouterOS command reference for /partitions/restore-config-from.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'partitions/restore-config-from'
__all__ = ['restore_config_from']


@_command(__routeros_path__)
def restore_config_from(*args: _Any, status: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/partitions/restore-config-from``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, status=status, **kwargs)
