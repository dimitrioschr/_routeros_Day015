"""RouterOS CLI command ``/beep``.

Beep the built-in speaker. Supported only on devices with a beeper. Check device pages at mikrotik.com
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'beep'
__all__ = ['beep']


@_command(__routeros_path__)
def beep(*args: _Any, frequency: _Any = None, length: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/beep``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, frequency=frequency, length=length, **kwargs)
