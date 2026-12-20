"""RouterOS CLI command ``/file/rsync-daemon/find``.

Built-in ``find`` verb for menu ``/file/rsync-daemon``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'file/rsync-daemon/find'
__all__ = ['find']


def find(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/file/rsync-daemon/find``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
