"""RouterOS CLI command ``/ip/ssh/import-host-key``.

Import and replace the private RSA, Ed25519 or ECDSA key from a specified file
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ip/ssh/import-host-key'
__all__ = ['import_host_key']


def import_host_key(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ip/ssh/import-host-key``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
