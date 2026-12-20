"""RouterOS CLI command ``/user-manager/user-profile/edit``.

Built-in ``edit`` verb for menu ``/user-manager/user-profile``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'user-manager/user-profile/edit'
__all__ = ['edit']


def edit(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/user-manager/user-profile/edit``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
