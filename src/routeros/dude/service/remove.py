"""RouterOS CLI command ``/dude/service/remove``.

Built-in ``remove`` verb for menu ``/dude/service``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'dude/service/remove'
__all__ = ['remove']


@_command(__routeros_path__)
def remove(*args: _Any, name: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/dude/service/remove``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, **kwargs)
