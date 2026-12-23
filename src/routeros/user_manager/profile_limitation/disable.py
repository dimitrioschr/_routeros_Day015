"""RouterOS CLI command ``/user-manager/profile-limitation/disable``.

Built-in ``disable`` verb for menu ``/user-manager/profile-limitation``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'user-manager/profile-limitation/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, profile: _Any = None, limitation: _Any = None, from_time: _Any = None, till_time: _Any = None, weekdays: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/user-manager/profile-limitation/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, profile=profile, limitation=limitation, from_time=from_time, till_time=till_time, weekdays=weekdays, **kwargs)
