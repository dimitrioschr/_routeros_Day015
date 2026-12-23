"""RouterOS CLI command ``/caps-man/datapath/comment``.

Built-in ``comment`` verb for menu ``/caps-man/datapath``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'caps-man/datapath/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, name: _Any = None, mtu: _Any = None, l2mtu: _Any = None, arp: _Any = None, client_to_client_forwarding: _Any = None, bridge: _Any = None, bridge_cost: _Any = None, bridge_horizon: _Any = None, openflow_switch: _Any = None, local_forwarding: _Any = None, vlan_mode: _Any = None, vlan_id: _Any = None, interface_list: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/caps-man/datapath/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, mtu=mtu, l2mtu=l2mtu, arp=arp, client_to_client_forwarding=client_to_client_forwarding, bridge=bridge, bridge_cost=bridge_cost, bridge_horizon=bridge_horizon, openflow_switch=openflow_switch, local_forwarding=local_forwarding, vlan_mode=vlan_mode, vlan_id=vlan_id, interface_list=interface_list, **kwargs)
