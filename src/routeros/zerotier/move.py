"""RouterOS CLI command ``/zerotier/move``.

Built-in ``move`` verb for menu ``/zerotier``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'zerotier/move'
__all__ = ['move']


def move(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/zerotier/move``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
