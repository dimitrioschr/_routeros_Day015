"""RouterOS CLI command ``/tool/graphing/queue/move``.

Built-in ``move`` verb for menu ``/tool/graphing/queue``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'tool/graphing/queue/move'
__all__ = ['move']


def move(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/tool/graphing/queue/move``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
