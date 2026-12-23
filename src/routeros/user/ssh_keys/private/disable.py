"""RouterOS CLI command ``/user/ssh-keys/private/disable``.

Built-in ``disable`` verb for menu ``/user/ssh-keys/private``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'user/ssh-keys/private/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, user: _Any = None, key_type: _Any = None, bits: _Any = None, info: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/user/ssh-keys/private/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, user=user, key_type=key_type, bits=bits, info=info, **kwargs)
