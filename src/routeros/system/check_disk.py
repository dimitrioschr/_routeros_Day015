"""RouterOS CLI command ``/system/check-disk``.

RouterOS command reference for /system/check-disk.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/check-disk'
__all__ = ['check_disk']


@_command(__routeros_path__)
def check_disk(*args: _Any, **kwargs: _Any) -> _Any:
    """Invoke ``/system/check-disk``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, **kwargs)
