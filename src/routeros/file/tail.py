"""RouterOS CLI command ``/file/tail``.

Prints the last lines of a file's contents. With as-value, the lines are returned as an array of strings in lines. See the Files guide.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'file/tail'
__all__ = ['tail']


@_command(__routeros_path__)
def tail(*args: _Any, n: _Any = None, numbered: _Any = None, lines: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/file/tail``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, n=n, numbered=numbered, lines=lines, **kwargs)
