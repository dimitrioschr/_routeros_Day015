"""RouterOS CLI command ``/app/check-update``.

RouterOS command reference for /app/check-update.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'app/check-update'
__all__ = ['check_update']


def check_update(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/app/check-update``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
