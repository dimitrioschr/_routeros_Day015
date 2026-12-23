"""RouterOS CLI command ``/cmr/client/pair``.

Initiate pairing process to CMR server.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'cmr/client/pair'
__all__ = ['pair']


@_command(__routeros_path__)
def pair(*args: _Any, username: _Any = None, password: _Any = None, address: _Any = None, status: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/cmr/client/pair``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, username=username, password=password, address=address, status=status, **kwargs)
