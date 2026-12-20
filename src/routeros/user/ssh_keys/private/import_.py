"""RouterOS CLI command ``/user/ssh-keys/private/import``.

Imports a private SSH key from a file in the router's root directory. Accepted formats: PKCS#1 PEM RSA ("BEGIN RSA PRIVATE KEY"), PKCS#8 ("BEGIN PRIVATE KEY") and encrypted PKCS#8 ("BEGIN ENCRYPTED PRIVATE KEY",...
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'user/ssh-keys/private/import'
__all__ = ['import_']


def import_(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/user/ssh-keys/private/import``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
