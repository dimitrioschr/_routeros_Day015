"""RouterOS CLI command ``/dude/ros/edit``.

Built-in ``edit`` verb for menu ``/dude/ros``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'dude/ros/edit'
__all__ = ['edit']


@_command(__routeros_path__)
def edit(*args: _Any, **kwargs: _Any) -> _Any:
    """Invoke ``/dude/ros/edit``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, **kwargs)
