"""RouterOS CLI command ``/dude/ros/lease/export``.

Built-in ``export`` verb for menu ``/dude/ros/lease``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'dude/ros/lease/export'
__all__ = ['export']


def export(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/dude/ros/lease/export``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
