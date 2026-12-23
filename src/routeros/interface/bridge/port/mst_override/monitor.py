"""RouterOS CLI command ``/interface/bridge/port/mst-override/monitor``.

RouterOS command reference for /interface/bridge/port/mst-override/monitor.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/bridge/port/mst-override/monitor'
__all__ = ['monitor']


@_command(__routeros_path__)
def monitor(*args: _Any, port: _Any = None, status: _Any = None, identifier: _Any = None, port_id: _Any = None, role: _Any = None, learning: _Any = None, forwarding: _Any = None, internal_root_path_cost: _Any = None, designated_bridge_id: _Any = None, designated_cost: _Any = None, designated_internal_cost: _Any = None, designated_port_id: _Any = None, designated_remaining_hops: _Any = None, tx_rx_bpdu: _Any = None, discard_transitions: _Any = None, forward_transitions: _Any = None, tx_rx_tc: _Any = None, topology_changes: _Any = None, last_topology_change: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/bridge/port/mst-override/monitor``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, port=port, status=status, identifier=identifier, port_id=port_id, role=role, learning=learning, forwarding=forwarding, internal_root_path_cost=internal_root_path_cost, designated_bridge_id=designated_bridge_id, designated_cost=designated_cost, designated_internal_cost=designated_internal_cost, designated_port_id=designated_port_id, designated_remaining_hops=designated_remaining_hops, tx_rx_bpdu=tx_rx_bpdu, discard_transitions=discard_transitions, forward_transitions=forward_transitions, tx_rx_tc=tx_rx_tc, topology_changes=topology_changes, last_topology_change=last_topology_change, **kwargs)
