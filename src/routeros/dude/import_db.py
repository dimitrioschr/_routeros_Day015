"""RouterOS CLI command ``/dude/import-db``.

RouterOS command reference for /dude/import-db.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'dude/import-db'
__all__ = ['import_db']


def import_db(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/dude/import-db``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
