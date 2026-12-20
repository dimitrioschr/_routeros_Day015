"""RouterOS CLI command ``/lcd/interface/display``.

RouterOS command reference for /lcd/interface/display.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'lcd/interface/display'
__all__ = ['display']


def display(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/lcd/interface/display``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
