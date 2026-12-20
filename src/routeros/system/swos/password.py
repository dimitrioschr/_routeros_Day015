"""RouterOS CLI command ``/system/swos/password``.

RouterOS command reference for /system/swos/password.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'system/swos/password'
__all__ = ['password']


def password(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/system/swos/password``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
