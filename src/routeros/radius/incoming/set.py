"""RouterOS CLI command ``/radius/incoming/set``.

Built-in ``set`` verb for menu ``/radius/incoming``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'radius/incoming/set'
__all__ = ['set']


def set(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/radius/incoming/set``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
