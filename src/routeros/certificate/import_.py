"""RouterOS CLI command ``/certificate/import``.

RouterOS command reference for /certificate/import.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'certificate/import'
__all__ = ['import_']


def import_(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/certificate/import``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
