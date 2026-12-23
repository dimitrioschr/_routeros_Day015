"""RouterOS CLI command ``/user-manager/user/disable``.

Built-in ``disable`` verb for menu ``/user-manager/user``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'user-manager/user/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, name: _Any = None, password: _Any = None, otp_secret: _Any = None, group: _Any = None, shared_users: _Any = None, caller_id: _Any = None, attributes: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/user-manager/user/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, password=password, otp_secret=otp_secret, group=group, shared_users=shared_users, caller_id=caller_id, attributes=attributes, **kwargs)
