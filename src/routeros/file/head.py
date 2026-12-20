"""RouterOS CLI command ``/file/head``.

Prints the first lines of a file's contents. With as-value, the lines are returned as an array of strings in lines. See the Files guide.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'file/head'
__all__ = ['head']


def head(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/file/head``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
