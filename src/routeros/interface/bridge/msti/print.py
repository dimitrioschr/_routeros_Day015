"""RouterOS CLI command ``/interface/bridge/msti/print``.

Built-in ``print`` verb for menu ``/interface/bridge/msti``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/bridge/msti/print'
__all__ = ['print']


@_command(__routeros_path__)
def print(*args: _Any, identifier: _Any = None, bridge: _Any = None, priority: _Any = None, vlan_mapping: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/bridge/msti/print``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, identifier=identifier, bridge=bridge, priority=priority, vlan_mapping=vlan_mapping, **kwargs)
