"""RouterOS CLI command ``/user/ssh-keys/private/import``.

Imports a private SSH key from a file in the router's root directory. Accepted formats: PKCS#1 PEM RSA ("BEGIN RSA PRIVATE KEY"), PKCS#8 ("BEGIN PRIVATE KEY") and encrypted PKCS#8 ("BEGIN ENCRYPTED PRIVATE KEY",...
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'user/ssh-keys/private/import'
__all__ = ['import_']


@_command(__routeros_path__)
def import_(*args: _Any, private_key_file: _Any = None, user: _Any = None, passphrase: _Any = None, info: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/user/ssh-keys/private/import``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, private_key_file=private_key_file, user=user, passphrase=passphrase, info=info, **kwargs)
