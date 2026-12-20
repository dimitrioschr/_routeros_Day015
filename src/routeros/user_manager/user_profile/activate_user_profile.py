"""RouterOS CLI command ``/user-manager/user-profile/activate-user-profile``.

Makes the profile the active one of the user. User Manager sends the speed of the profile to the connected sessions of the user with a CoA request.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'user-manager/user-profile/activate-user-profile'
__all__ = ['activate_user_profile']


def activate_user_profile(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/user-manager/user-profile/activate-user-profile``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
