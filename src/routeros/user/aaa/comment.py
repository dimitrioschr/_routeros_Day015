"""RouterOS CLI command ``/user/aaa/comment``.

Built-in ``comment`` verb for menu ``/user/aaa``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'user/aaa/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, use_radius: _Any = None, accounting: _Any = None, interim_update: _Any = None, default_group: _Any = None, exclude_groups: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/user/aaa/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, use_radius=use_radius, accounting=accounting, interim_update=interim_update, default_group=default_group, exclude_groups=exclude_groups, **kwargs)
