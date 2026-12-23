"""RouterOS CLI command ``/interface/pptp-server/comment``.

Built-in ``comment`` verb for menu ``/interface/pptp-server``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/pptp-server/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, name: _Any = None, user: _Any = None, mtu: _Any = None, mru: _Any = None, client_address: _Any = None, uptime: _Any = None, encoding: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/pptp-server/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, user=user, mtu=mtu, mru=mru, client_address=client_address, uptime=uptime, encoding=encoding, **kwargs)
