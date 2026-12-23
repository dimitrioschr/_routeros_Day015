"""RouterOS CLI command ``/ip/ipsec/key/rsa/import``.

Import key from file.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/ipsec/key/rsa/import'
__all__ = ['import_']


@_command(__routeros_path__)
def import_(*args: _Any, file_name: _Any = None, name: _Any = None, passphrase: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/ipsec/key/rsa/import``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, file_name=file_name, name=name, passphrase=passphrase, **kwargs)
