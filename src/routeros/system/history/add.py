"""RouterOS CLI command ``/system/history/add``.

Built-in ``add`` verb for menu ``/system/history``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'system/history/add'
__all__ = ['add']


def add(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/system/history/add``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
