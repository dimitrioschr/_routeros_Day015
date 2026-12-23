"""RouterOS CLI command ``/caps-man/remote-cap/set-identity``.

RouterOS command reference for /caps-man/remote-cap/set-identity.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'caps-man/remote-cap/set-identity'
__all__ = ['set_identity']


@_command(__routeros_path__)
def set_identity(*args: _Any, identity: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/caps-man/remote-cap/set-identity``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, identity=identity, **kwargs)
