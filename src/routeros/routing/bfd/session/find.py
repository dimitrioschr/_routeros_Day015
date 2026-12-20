"""RouterOS CLI command ``/routing/bfd/session/find``.

Built-in ``find`` verb for menu ``/routing/bfd/session``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'routing/bfd/session/find'
__all__ = ['find']


def find(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/routing/bfd/session/find``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
