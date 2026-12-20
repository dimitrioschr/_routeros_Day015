"""RouterOS CLI command ``/routing/ospf/area/get``.

Built-in ``get`` verb for menu ``/routing/ospf/area``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'routing/ospf/area/get'
__all__ = ['get']


def get(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/routing/ospf/area/get``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
