"""RouterOS CLI command ``/user/active/set``.

Built-in ``set`` verb for menu ``/user/active``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'user/active/set'
__all__ = ['set']


def set(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/user/active/set``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
