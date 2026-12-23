"""RouterOS CLI command ``/system/logging/comment``.

Built-in ``comment`` verb for menu ``/system/logging``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/logging/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, topics: _Any = None, prefix: _Any = None, regex: _Any = None, action: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/logging/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, topics=topics, prefix=prefix, regex=regex, action=action, **kwargs)
