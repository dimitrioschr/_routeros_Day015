"""RouterOS CLI command ``/ip/socks/users/disable``.

Built-in ``disable`` verb for menu ``/ip/socks/users``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/socks/users/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, name: _Any = None, password: _Any = None, only_one: _Any = None, rate_limit: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/socks/users/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, password=password, only_one=only_one, rate_limit=rate_limit, **kwargs)
