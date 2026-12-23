"""RouterOS CLI command ``/system/ntp/client/servers/comment``.

Built-in ``comment`` verb for menu ``/system/ntp/client/servers``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/ntp/client/servers/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, address: _Any = None, min_poll: _Any = None, max_poll: _Any = None, iburst: _Any = None, auth_key: _Any = None, resolved_address: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/ntp/client/servers/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, address=address, min_poll=min_poll, max_poll=max_poll, iburst=iburst, auth_key=auth_key, resolved_address=resolved_address, **kwargs)
