"""RouterOS CLI command ``/routing/rpki/session/comment``.

Built-in ``comment`` verb for menu ``/routing/rpki/session``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'routing/rpki/session/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, group: _Any = None, address: _Any = None, port: _Any = None, state: _Any = None, version: _Any = None, session: _Any = None, serial: _Any = None, expires: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/routing/rpki/session/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, group=group, address=address, port=port, state=state, version=version, session=session, serial=serial, expires=expires, **kwargs)
