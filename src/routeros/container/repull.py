"""RouterOS CLI command ``/container/repull``.

RouterOS command reference for /container/repull.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'container/repull'
__all__ = ['repull']


def repull(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/container/repull``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
