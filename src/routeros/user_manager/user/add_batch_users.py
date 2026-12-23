"""RouterOS CLI command ``/user-manager/user/add-batch-users``.

Creates users with random names and passwords.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'user-manager/user/add-batch-users'
__all__ = ['add_batch_users']


@_command(__routeros_path__)
def add_batch_users(*args: _Any, username_length: _Any = None, number_of_users: _Any = None, username_prefix: _Any = None, password_length: _Any = None, username_characters: _Any = None, password_characters: _Any = None, profile: _Any = None, group: _Any = None, caller_id: _Any = None, shared_users: _Any = None, disabled: _Any = None, comment: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/user-manager/user/add-batch-users``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, username_length=username_length, number_of_users=number_of_users, username_prefix=username_prefix, password_length=password_length, username_characters=username_characters, password_characters=password_characters, profile=profile, group=group, caller_id=caller_id, shared_users=shared_users, disabled=disabled, comment=comment, **kwargs)
