"""RouterOS CLI command ``/dude/ros/address/remove``.

Built-in ``remove`` verb for menu ``/dude/ros/address``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'dude/ros/address/remove'
__all__ = ['remove']


def remove(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/dude/ros/address/remove``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
