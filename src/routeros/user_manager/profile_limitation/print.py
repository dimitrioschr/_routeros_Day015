"""RouterOS CLI command ``/user-manager/profile-limitation/print``.

Built-in ``print`` verb for menu ``/user-manager/profile-limitation``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'user-manager/profile-limitation/print'
__all__ = ['print']


def print(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/user-manager/profile-limitation/print``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
