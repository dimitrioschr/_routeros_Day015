"""RouterOS CLI command ``/lcd/backlight``.

RouterOS command reference for /lcd/backlight.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'lcd/backlight'
__all__ = ['backlight']


def backlight(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/lcd/backlight``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
