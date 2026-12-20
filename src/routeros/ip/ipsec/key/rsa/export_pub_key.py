"""RouterOS CLI command ``/ip/ipsec/key/rsa/export-pub-key``.

Export public key to file from one of the existing private keys.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ip/ipsec/key/rsa/export-pub-key'
__all__ = ['export_pub_key']


def export_pub_key(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ip/ipsec/key/rsa/export-pub-key``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
