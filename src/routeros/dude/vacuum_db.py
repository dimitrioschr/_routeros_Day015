"""RouterOS CLI command ``/dude/vacuum-db``.

RouterOS command reference for /dude/vacuum-db.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'dude/vacuum-db'
__all__ = ['vacuum_db']


def vacuum_db(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/dude/vacuum-db``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
