"""RouterOS CLI command ``/interface/macsec/profile/comment``.

Built-in ``comment`` verb for menu ``/interface/macsec/profile``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/macsec/profile/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, name: _Any = None, ciphers: _Any = None, server_priority: _Any = None, default_name: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/macsec/profile/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, ciphers=ciphers, server_priority=server_priority, default_name=default_name, **kwargs)
