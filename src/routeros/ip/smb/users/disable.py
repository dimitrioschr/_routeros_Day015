"""RouterOS CLI command ``/ip/smb/users/disable``.

Built-in ``disable`` verb for menu ``/ip/smb/users``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/smb/users/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, name: _Any = None, password: _Any = None, read_only: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/smb/users/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, password=password, read_only=read_only, **kwargs)
