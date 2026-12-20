"""RouterOS CLI command ``/certificate/add-scep``.

RouterOS command reference for /certificate/add-scep.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'certificate/add-scep'
__all__ = ['add_scep']


def add_scep(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/certificate/add-scep``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
