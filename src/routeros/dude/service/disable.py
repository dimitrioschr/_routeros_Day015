"""RouterOS CLI command ``/dude/service/disable``.

Built-in ``disable`` verb for menu ``/dude/service``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'dude/service/disable'
__all__ = ['disable']


def disable(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/dude/service/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
