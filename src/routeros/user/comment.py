"""RouterOS CLI command ``/user/comment``.

Built-in ``comment`` verb for menu ``/user``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'user/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, name: _Any = None, group: _Any = None, password: _Any = None, inactivity_timeout: _Any = None, inactivity_policy: _Any = None, address: _Any = None, last_logged_in: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/user/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, group=group, password=password, inactivity_timeout=inactivity_timeout, inactivity_policy=inactivity_policy, address=address, last_logged_in=last_logged_in, **kwargs)
