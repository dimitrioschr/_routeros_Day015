"""RouterOS CLI command ``/system/resource/print``.

Built-in ``print`` verb for menu ``/system/resource``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'system/resource/print'
__all__ = ['print']


def print(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/system/resource/print``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
