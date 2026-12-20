"""RouterOS CLI command ``/ip/service/add``.

Built-in ``add`` verb for menu ``/ip/service``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ip/service/add'
__all__ = ['add']


def add(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ip/service/add``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
