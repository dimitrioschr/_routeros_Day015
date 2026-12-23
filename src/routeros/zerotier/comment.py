"""RouterOS CLI command ``/zerotier/comment``.

Built-in ``comment`` verb for menu ``/zerotier``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'zerotier/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, name: _Any = None, disabled: _Any = None, port: _Any = None, identity: _Any = None, interfaces: _Any = None, route_distance: _Any = None, backup_priorities: _Any = None, identity_public: _Any = None, state: _Any = None, moons: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/zerotier/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, disabled=disabled, port=port, identity=identity, interfaces=interfaces, route_distance=route_distance, backup_priorities=backup_priorities, identity_public=identity_public, state=state, moons=moons, **kwargs)
