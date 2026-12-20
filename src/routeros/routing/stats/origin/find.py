"""RouterOS CLI command ``/routing/stats/origin/find``.

Built-in ``find`` verb for menu ``/routing/stats/origin``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'routing/stats/origin/find'
__all__ = ['find']


def find(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/routing/stats/origin/find``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
