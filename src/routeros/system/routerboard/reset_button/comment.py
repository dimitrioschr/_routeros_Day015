"""RouterOS CLI command ``/system/routerboard/reset-button/comment``.

Built-in ``comment`` verb for menu ``/system/routerboard/reset-button``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/routerboard/reset-button/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, enabled: _Any = None, hold_time: _Any = None, on_event: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/routerboard/reset-button/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, enabled=enabled, hold_time=hold_time, on_event=on_event, **kwargs)
