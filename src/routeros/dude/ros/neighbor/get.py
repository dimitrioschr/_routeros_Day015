"""RouterOS CLI command ``/dude/ros/neighbor/get``.

Built-in ``get`` verb for menu ``/dude/ros/neighbor``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'dude/ros/neighbor/get'
__all__ = ['get']


def get(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/dude/ros/neighbor/get``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
