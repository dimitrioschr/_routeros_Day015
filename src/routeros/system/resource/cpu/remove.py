"""RouterOS CLI command ``/system/resource/cpu/remove``.

Built-in ``remove`` verb for menu ``/system/resource/cpu``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'system/resource/cpu/remove'
__all__ = ['remove']


def remove(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/system/resource/cpu/remove``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
