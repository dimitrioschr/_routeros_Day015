"""RouterOS CLI command ``/lcd/take-screenshot``.

RouterOS command reference for /lcd/take-screenshot.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'lcd/take-screenshot'
__all__ = ['take_screenshot']


@_command(__routeros_path__)
def take_screenshot(*args: _Any, file_name: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/lcd/take-screenshot``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, file_name=file_name, **kwargs)
