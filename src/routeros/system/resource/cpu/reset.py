"""RouterOS CLI command ``/system/resource/cpu/reset``.

Built-in ``reset`` verb for menu ``/system/resource/cpu``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'system/resource/cpu/reset'
__all__ = ['reset']


def reset(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/system/resource/cpu/reset``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
