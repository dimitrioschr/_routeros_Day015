"""RouterOS CLI command ``/routing/ospf/neighbor/find``.

Built-in ``find`` verb for menu ``/routing/ospf/neighbor``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'routing/ospf/neighbor/find'
__all__ = ['find']


def find(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/routing/ospf/neighbor/find``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
