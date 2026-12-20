"""RouterOS CLI command ``/dude/ros/neighbor/comment``.

Built-in ``comment`` verb for menu ``/dude/ros/neighbor``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'dude/ros/neighbor/comment'
__all__ = ['comment']


def comment(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/dude/ros/neighbor/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
