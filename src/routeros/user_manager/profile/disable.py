"""RouterOS CLI command ``/user-manager/profile/disable``.

Built-in ``disable`` verb for menu ``/user-manager/profile``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'user-manager/profile/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, name: _Any = None, validity: _Any = None, name_for_users: _Any = None, starts_when: _Any = None, price: _Any = None, override_shared_users: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/user-manager/profile/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, validity=validity, name_for_users=name_for_users, starts_when=starts_when, price=price, override_shared_users=override_shared_users, **kwargs)
