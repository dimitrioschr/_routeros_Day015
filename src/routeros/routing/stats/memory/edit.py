"""RouterOS CLI command ``/routing/stats/memory/edit``.

Built-in ``edit`` verb for menu ``/routing/stats/memory``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'routing/stats/memory/edit'
__all__ = ['edit']


def edit(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/routing/stats/memory/edit``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
