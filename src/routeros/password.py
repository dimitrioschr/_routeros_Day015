"""RouterOS CLI command ``/password``.

RouterOS command reference for /password.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'password'
__all__ = ['password']


@_command(__routeros_path__)
def password(*args: _Any, old_password: _Any = None, new_password: _Any = None, confirm_new_password: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/password``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, old_password=old_password, new_password=new_password, confirm_new_password=confirm_new_password, **kwargs)
