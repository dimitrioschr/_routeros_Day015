"""RouterOS CLI command ``/system/reboot``.

RouterOS command reference for /system/reboot.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/reboot'
__all__ = ['reboot']


@_command(__routeros_path__)
def reboot(*args: _Any, **kwargs: _Any) -> _Any:
    """Invoke ``/system/reboot``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, **kwargs)
