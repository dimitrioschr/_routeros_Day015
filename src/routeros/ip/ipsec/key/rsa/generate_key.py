"""RouterOS CLI command ``/ip/ipsec/key/rsa/generate-key``.

Generate a private key. Takes two parameters, name of the newly generated key and key size 1024,2048 and 4096.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/ipsec/key/rsa/generate-key'
__all__ = ['generate_key']


@_command(__routeros_path__)
def generate_key(*args: _Any, name: _Any = None, key_size: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/ipsec/key/rsa/generate-key``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, key_size=key_size, **kwargs)
