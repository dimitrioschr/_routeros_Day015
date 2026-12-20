"""RouterOS CLI command ``/undo``.

RouterOS command reference for /undo.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'undo'
__all__ = ['undo']


def undo(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/undo``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
