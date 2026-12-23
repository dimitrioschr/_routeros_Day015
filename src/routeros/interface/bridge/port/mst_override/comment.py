"""RouterOS CLI command ``/interface/bridge/port/mst-override/comment``.

Built-in ``comment`` verb for menu ``/interface/bridge/port/mst-override``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/bridge/port/mst-override/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, interface: _Any = None, identifier: _Any = None, priority: _Any = None, internal_path_cost: _Any = None, debug_info: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/bridge/port/mst-override/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, interface=interface, identifier=identifier, priority=priority, internal_path_cost=internal_path_cost, debug_info=debug_info, **kwargs)
