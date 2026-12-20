"""RouterOS CLI command ``/user-manager/user/group/export``.

Built-in ``export`` verb for menu ``/user-manager/user/group``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'user-manager/user/group/export'
__all__ = ['export']


def export(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/user-manager/user/group/export``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
