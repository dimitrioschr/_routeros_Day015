"""RouterOS CLI command ``/interface/bridge/msti/monitor``.

RouterOS command reference for /interface/bridge/msti/monitor.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/bridge/msti/monitor'
__all__ = ['monitor']


@_command(__routeros_path__)
def monitor(*args: _Any, state: _Any = None, identifier: _Any = None, current_mac_address: _Any = None, bridge_id: _Any = None, root_bridge: _Any = None, regional_root_bridge_id: _Any = None, root_path_cost: _Any = None, root_port: _Any = None, port_count: _Any = None, designated_port_count: _Any = None, topology_changes: _Any = None, last_topology_change: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/bridge/msti/monitor``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, state=state, identifier=identifier, current_mac_address=current_mac_address, bridge_id=bridge_id, root_bridge=root_bridge, regional_root_bridge_id=regional_root_bridge_id, root_path_cost=root_path_cost, root_port=root_port, port_count=port_count, designated_port_count=designated_port_count, topology_changes=topology_changes, last_topology_change=last_topology_change, **kwargs)
