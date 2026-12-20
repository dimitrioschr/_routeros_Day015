"""RouterOS CLI command ``/queue/simple/remove``.

Built-in ``remove`` verb for menu ``/queue/simple``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'queue/simple/remove'
__all__ = ['remove']


def remove(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/queue/simple/remove``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
