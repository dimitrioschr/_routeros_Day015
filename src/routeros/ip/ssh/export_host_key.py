"""RouterOS CLI command ``/ip/ssh/export-host-key``.

Export public and private RSA, Ed25519 and ECDSA keys to files.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ip/ssh/export-host-key'
__all__ = ['export_host_key']


def export_host_key(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ip/ssh/export-host-key``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
