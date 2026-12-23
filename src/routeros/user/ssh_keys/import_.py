"""RouterOS CLI command ``/user/ssh-keys/import``.

Imports a public SSH key from a file in the router's root directory and assigns it to a user. Accepted formats: OpenSSH single-line, PKCS#1 PEM ("BEGIN RSA PUBLIC KEY") and PKCS#8/SPKI PEM ("BEGIN PUBLIC KEY"). See...
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'user/ssh-keys/import'
__all__ = ['import_']


@_command(__routeros_path__)
def import_(*args: _Any, public_key_file: _Any = None, user: _Any = None, info: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/user/ssh-keys/import``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, public_key_file=public_key_file, user=user, info=info, **kwargs)
