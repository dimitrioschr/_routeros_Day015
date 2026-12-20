"""RouterOS CLI command ``/system/ntp/key/move``.

Built-in ``move`` verb for menu ``/system/ntp/key``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'system/ntp/key/move'
__all__ = ['move']


def move(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/system/ntp/key/move``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
