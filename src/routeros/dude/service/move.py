"""RouterOS CLI command ``/dude/service/move``.

Built-in ``move`` verb for menu ``/dude/service``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'dude/service/move'
__all__ = ['move']


def move(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/dude/service/move``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
