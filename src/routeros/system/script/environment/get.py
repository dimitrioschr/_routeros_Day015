"""RouterOS CLI command ``/system/script/environment/get``.

Built-in ``get`` verb for menu ``/system/script/environment``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'system/script/environment/get'
__all__ = ['get']


def get(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/system/script/environment/get``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
