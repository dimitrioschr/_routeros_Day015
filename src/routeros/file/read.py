"""RouterOS CLI command ``/file/read``.

Reads a chunk of a file's contents and returns it as a string in data. Works with files of any size, unlike the contents property, which is limited to just under 60 KiB. See the Files guide.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'file/read'
__all__ = ['read']


def read(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/file/read``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
