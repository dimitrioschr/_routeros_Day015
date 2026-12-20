"""RouterOS CLI command ``/user-manager/advanced/add``.

Built-in ``add`` verb for menu ``/user-manager/advanced``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'user-manager/advanced/add'
__all__ = ['add']


def add(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/user-manager/advanced/add``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
