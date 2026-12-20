"""RouterOS CLI command ``/user/ssh-keys/import``.

Imports a public SSH key from a file in the router's root directory and assigns it to a user. Accepted formats: OpenSSH single-line, PKCS#1 PEM ("BEGIN RSA PUBLIC KEY") and PKCS#8/SPKI PEM ("BEGIN PUBLIC KEY"). See...
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'user/ssh-keys/import'
__all__ = ['import_']


def import_(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/user/ssh-keys/import``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
