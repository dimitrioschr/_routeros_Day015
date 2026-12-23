"""RouterOS CLI command ``/user/expire-password``.

Expires the selected users' passwords (sets the E flag in /user). At the next interactive login the user is asked to set a new password; setting a new password with /user/set also clears the flag. See User for the...
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'user/expire-password'
__all__ = ['expire_password']


@_command(__routeros_path__)
def expire_password(*args: _Any, name: _Any = None, group: _Any = None, password: _Any = None, inactivity_timeout: _Any = None, inactivity_policy: _Any = None, address: _Any = None, last_logged_in: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/user/expire-password``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, group=group, password=password, inactivity_timeout=inactivity_timeout, inactivity_policy=inactivity_policy, address=address, last_logged_in=last_logged_in, **kwargs)
