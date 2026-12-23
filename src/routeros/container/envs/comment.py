"""RouterOS CLI command ``/container/envs/comment``.

Built-in ``comment`` verb for menu ``/container/envs``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'container/envs/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, list: _Any = None, key: _Any = None, value: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/container/envs/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, list=list, key=key, value=value, **kwargs)
