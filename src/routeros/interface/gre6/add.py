"""RouterOS CLI command ``/interface/gre6/add``.

Built-in ``add`` verb for menu ``/interface/gre6``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/gre6/add'
__all__ = ['add']


def add(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/gre6/add``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
