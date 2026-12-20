"""RouterOS CLI command ``/dude/ros/arp/remove``.

Built-in ``remove`` verb for menu ``/dude/ros/arp``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'dude/ros/arp/remove'
__all__ = ['remove']


def remove(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/dude/ros/arp/remove``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
