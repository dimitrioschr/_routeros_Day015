"""RouterOS CLI command ``/ip/socks/connections/comment``.

Built-in ``comment`` verb for menu ``/ip/socks/connections``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/socks/connections/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, src_address: _Any = None, dst_address: _Any = None, type: _Any = None, tx: _Any = None, rx: _Any = None, user: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/socks/connections/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, src_address=src_address, dst_address=dst_address, type=type, tx=tx, rx=rx, user=user, **kwargs)
