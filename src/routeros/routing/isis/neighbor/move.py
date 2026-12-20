"""RouterOS CLI command ``/routing/isis/neighbor/move``.

Built-in ``move`` verb for menu ``/routing/isis/neighbor``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'routing/isis/neighbor/move'
__all__ = ['move']


def move(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/routing/isis/neighbor/move``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
