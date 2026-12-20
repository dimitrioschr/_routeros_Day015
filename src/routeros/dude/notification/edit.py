"""RouterOS CLI command ``/dude/notification/edit``.

Built-in ``edit`` verb for menu ``/dude/notification``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'dude/notification/edit'
__all__ = ['edit']


def edit(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/dude/notification/edit``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
