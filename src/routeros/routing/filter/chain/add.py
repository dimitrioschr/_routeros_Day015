"""RouterOS CLI command ``/routing/filter/chain/add``.

Built-in ``add`` verb for menu ``/routing/filter/chain``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'routing/filter/chain/add'
__all__ = ['add']


def add(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/routing/filter/chain/add``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
