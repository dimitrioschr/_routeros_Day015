"""RouterOS CLI command ``/routing/bfd/authentication/disable``.

Built-in ``disable`` verb for menu ``/routing/bfd/authentication``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'routing/bfd/authentication/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, keyring: _Any = None, key_id: _Any = None, type: _Any = None, key: _Any = None, transmit_after: _Any = None, accept_before: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/routing/bfd/authentication/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, keyring=keyring, key_id=key_id, type=type, key=key, transmit_after=transmit_after, accept_before=accept_before, **kwargs)
