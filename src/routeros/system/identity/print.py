"""RouterOS CLI command ``/system/identity/print``.

Built-in ``print`` verb for menu ``/system/identity``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'system/identity/print'
__all__ = ['print']


def print(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/system/identity/print``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
