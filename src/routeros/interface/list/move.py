"""RouterOS CLI command ``/interface/list/move``.

Built-in ``move`` verb for menu ``/interface/list``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/list/move'
__all__ = ['move']


@_command(__routeros_path__)
def move(*args: _Any, name: _Any = None, include: _Any = None, exclude: _Any = None, dynamic: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/list/move``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, include=include, exclude=exclude, dynamic=dynamic, **kwargs)
