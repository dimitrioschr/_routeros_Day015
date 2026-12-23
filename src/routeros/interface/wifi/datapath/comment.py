"""RouterOS CLI command ``/interface/wifi/datapath/comment``.

Built-in ``comment`` verb for menu ``/interface/wifi/datapath``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/wifi/datapath/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, name: _Any = None, bridge: _Any = None, bridge_cost: _Any = None, bridge_horizon: _Any = None, openflow_switch: _Any = None, client_isolation: _Any = None, traffic_processing: _Any = None, vlan_id: _Any = None, interface_list: _Any = None, batman_adv: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/wifi/datapath/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, bridge=bridge, bridge_cost=bridge_cost, bridge_horizon=bridge_horizon, openflow_switch=openflow_switch, client_isolation=client_isolation, traffic_processing=traffic_processing, vlan_id=vlan_id, interface_list=interface_list, batman_adv=batman_adv, **kwargs)
