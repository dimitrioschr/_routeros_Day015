"""RouterOS CLI command ``/file/tail``.

Prints the last lines of a file's contents. With as-value, the lines are returned as an array of strings in lines. See the Files guide.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'file/tail'
__all__ = ['tail']


def tail(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/file/tail``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
