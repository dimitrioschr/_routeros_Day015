"""RouterOS CLI command ``/system/routerboard/usb/comment``.

Built-in ``comment`` verb for menu ``/system/routerboard/usb``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'system/routerboard/usb/comment'
__all__ = ['comment']


def comment(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/system/routerboard/usb/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
