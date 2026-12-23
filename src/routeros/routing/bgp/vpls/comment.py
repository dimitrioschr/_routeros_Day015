"""RouterOS CLI command ``/routing/bgp/vpls/comment``.

Built-in ``comment`` verb for menu ``/routing/bgp/vpls``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'routing/bgp/vpls/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, name: _Any = None, vrf: _Any = None, rd: _Any = None, site_id: _Any = None, cisco_id: _Any = None, import_route_targets: _Any = None, export_route_targets: _Any = None, local_pref: _Any = None, interface_list: _Any = None, pw_type: _Any = None, pw_l2mtu: _Any = None, pw_control_word: _Any = None, bridge: _Any = None, bridge_cost: _Any = None, bridge_horizon: _Any = None, bridge_pvid: _Any = None, current_peers: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/routing/bgp/vpls/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, vrf=vrf, rd=rd, site_id=site_id, cisco_id=cisco_id, import_route_targets=import_route_targets, export_route_targets=export_route_targets, local_pref=local_pref, interface_list=interface_list, pw_type=pw_type, pw_l2mtu=pw_l2mtu, pw_control_word=pw_control_word, bridge=bridge, bridge_cost=bridge_cost, bridge_horizon=bridge_horizon, bridge_pvid=bridge_pvid, current_peers=current_peers, **kwargs)
