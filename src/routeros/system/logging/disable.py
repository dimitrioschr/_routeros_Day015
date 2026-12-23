"""RouterOS CLI command ``/system/logging/disable``.

Built-in ``disable`` verb for menu ``/system/logging``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/logging/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, topics: _Any = None, prefix: _Any = None, regex: _Any = None, action: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/logging/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, topics=topics, prefix=prefix, regex=regex, action=action, **kwargs)
