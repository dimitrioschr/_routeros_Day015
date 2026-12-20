"""RouterOS CLI command ``/user-manager/attribute/print``.

Built-in ``print`` verb for menu ``/user-manager/attribute``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'user-manager/attribute/print'
__all__ = ['print']


def print(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/user-manager/attribute/print``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
