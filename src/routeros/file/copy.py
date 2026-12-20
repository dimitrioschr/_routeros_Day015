"""RouterOS CLI command ``/file/copy``.

Copies a file or directory. Directories are copied recursively, with all their contents. See the Files guide.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'file/copy'
__all__ = ['copy']


def copy(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/file/copy``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
