"""RouterOS CLI command ``/safe-mode/disable``.

Built-in ``disable`` verb for menu ``/safe-mode``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'safe-mode/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, enabled: _Any = None, user: _Any = None, current: _Any = None, owner: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/safe-mode/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, enabled=enabled, user=user, current=current, owner=owner, **kwargs)
