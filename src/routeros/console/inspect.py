"""RouterOS CLI command ``/console/inspect``.

RouterOS command reference for /console/inspect.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'console/inspect'
__all__ = ['inspect']


def inspect(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/console/inspect``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
