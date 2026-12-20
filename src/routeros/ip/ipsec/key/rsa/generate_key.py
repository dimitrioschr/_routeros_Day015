"""RouterOS CLI command ``/ip/ipsec/key/rsa/generate-key``.

Generate a private key. Takes two parameters, name of the newly generated key and key size 1024,2048 and 4096.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ip/ipsec/key/rsa/generate-key'
__all__ = ['generate_key']


def generate_key(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ip/ipsec/key/rsa/generate-key``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
