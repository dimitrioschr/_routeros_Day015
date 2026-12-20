"""RouterOS CLI command ``/ppp/profile/add``.

Built-in ``add`` verb for menu ``/ppp/profile``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ppp/profile/add'
__all__ = ['add']


def add(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ppp/profile/add``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
