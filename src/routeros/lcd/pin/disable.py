"""RouterOS CLI command ``/lcd/pin/disable``.

Built-in ``disable`` verb for menu ``/lcd/pin``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'lcd/pin/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, pin_number: _Any = None, hide_pin_number: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/lcd/pin/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, pin_number=pin_number, hide_pin_number=hide_pin_number, **kwargs)
