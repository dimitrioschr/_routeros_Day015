"""RouterOS CLI command ``/user-manager/user-profile/comment``.

Built-in ``comment`` verb for menu ``/user-manager/user-profile``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'user-manager/user-profile/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, user: _Any = None, profile: _Any = None, state: _Any = None, end_time: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/user-manager/user-profile/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, user=user, profile=profile, state=state, end_time=end_time, **kwargs)
