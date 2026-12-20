"""RouterOS CLI command ``/certificate/add-acme``.

RouterOS command reference for /certificate/add-acme.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'certificate/add-acme'
__all__ = ['add_acme']


def add_acme(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/certificate/add-acme``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
