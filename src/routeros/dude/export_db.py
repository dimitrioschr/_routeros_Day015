"""RouterOS CLI command ``/dude/export-db``.

RouterOS command reference for /dude/export-db.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'dude/export-db'
__all__ = ['export_db']


def export_db(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/dude/export-db``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
