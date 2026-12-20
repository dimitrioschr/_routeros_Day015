"""RouterOS CLI command ``/app/remove``.

Removes the app entry. Run cleanup first to remove its data and containers. This cannot be used to remove built-in apps.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'app/remove'
__all__ = ['remove']


def remove(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/app/remove``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
