"""RouterOS CLI command ``/quit``.

RouterOS command reference for /quit.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'quit'
__all__ = ['quit']


def quit(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/quit``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
