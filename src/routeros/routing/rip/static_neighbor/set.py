"""RouterOS CLI command ``/routing/rip/static-neighbor/set``.

Built-in ``set`` verb for menu ``/routing/rip/static-neighbor``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'routing/rip/static-neighbor/set'
__all__ = ['set']


def set(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/routing/rip/static-neighbor/set``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
