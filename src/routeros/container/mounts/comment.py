"""RouterOS CLI command ``/container/mounts/comment``.

Built-in ``comment`` verb for menu ``/container/mounts``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'container/mounts/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, list: _Any = None, src: _Any = None, dst: _Any = None, mode: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/container/mounts/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, list=list, src=src, dst=dst, mode=mode, **kwargs)
