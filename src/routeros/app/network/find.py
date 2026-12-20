"""RouterOS CLI command ``/app/network/find``.

Built-in ``find`` verb for menu ``/app/network``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'app/network/find'
__all__ = ['find']


def find(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/app/network/find``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
