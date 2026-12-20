"""RouterOS CLI command ``/system/device-mode/reset``.

Built-in ``reset`` verb for menu ``/system/device-mode``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'system/device-mode/reset'
__all__ = ['reset']


def reset(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/system/device-mode/reset``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
