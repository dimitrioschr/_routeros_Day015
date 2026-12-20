"""RouterOS CLI command ``/cmr/wifi/reset``.

Built-in ``reset`` verb for menu ``/cmr/wifi``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'cmr/wifi/reset'
__all__ = ['reset']


def reset(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/cmr/wifi/reset``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
