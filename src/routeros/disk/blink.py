"""RouterOS CLI command ``/disk/blink``.

RouterOS command reference for /disk/blink.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'disk/blink'
__all__ = ['blink']


@_command(__routeros_path__)
def blink(*args: _Any, slots: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/disk/blink``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, slots=slots, **kwargs)
