"""RouterOS CLI command ``/user/expire-password``.

Expires the selected users' passwords (sets the E flag in /user). At the next interactive login the user is asked to set a new password; setting a new password with /user/set also clears the flag. See User for the...
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'user/expire-password'
__all__ = ['expire_password']


def expire_password(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/user/expire-password``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
