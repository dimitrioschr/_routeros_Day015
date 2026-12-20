"""RouterOS CLI command ``/user-manager/user/add-batch-users``.

Creates users with random names and passwords.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'user-manager/user/add-batch-users'
__all__ = ['add_batch_users']


def add_batch_users(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/user-manager/user/add-batch-users``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
