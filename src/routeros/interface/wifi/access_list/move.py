"""RouterOS CLI command ``/interface/wifi/access-list/move``.

Built-in ``move`` verb for menu ``/interface/wifi/access-list``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/wifi/access-list/move'
__all__ = ['move']


def move(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/wifi/access-list/move``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
