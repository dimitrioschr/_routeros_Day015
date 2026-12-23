"""RouterOS CLI command ``/ip/socksify/comment``.

Built-in ``comment`` verb for menu ``/ip/socksify``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/socksify/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, name: _Any = None, connection_timeout: _Any = None, port: _Any = None, socks5_server: _Any = None, socks5_port: _Any = None, socks5_user: _Any = None, socks5_password: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/socksify/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, connection_timeout=connection_timeout, port=port, socks5_server=socks5_server, socks5_port=socks5_port, socks5_user=socks5_user, socks5_password=socks5_password, **kwargs)
