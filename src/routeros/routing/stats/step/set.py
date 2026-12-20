"""RouterOS CLI command ``/routing/stats/step/set``.

Built-in ``set`` verb for menu ``/routing/stats/step``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'routing/stats/step/set'
__all__ = ['set']


def set(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/routing/stats/step/set``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
