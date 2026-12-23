"""RouterOS CLI command ``/interface/vpls/comment``.

Built-in ``comment`` verb for menu ``/interface/vpls``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/vpls/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, name: _Any = None, mtu: _Any = None, mac_address: _Any = None, arp: _Any = None, arp_timeout: _Any = None, disable_running_check: _Any = None, peer: _Any = None, vpls_id: _Any = None, cisco_static_id: _Any = None, pw_type: _Any = None, pw_l2mtu: _Any = None, pw_control_word: _Any = None, bridge: _Any = None, bridge_cost: _Any = None, bridge_horizon: _Any = None, bridge_pvid: _Any = None, bgp_vpls: _Any = None, bgp_vpls_prfx: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/vpls/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, mtu=mtu, mac_address=mac_address, arp=arp, arp_timeout=arp_timeout, disable_running_check=disable_running_check, peer=peer, vpls_id=vpls_id, cisco_static_id=cisco_static_id, pw_type=pw_type, pw_l2mtu=pw_l2mtu, pw_control_word=pw_control_word, bridge=bridge, bridge_cost=bridge_cost, bridge_horizon=bridge_horizon, bridge_pvid=bridge_pvid, bgp_vpls=bgp_vpls, bgp_vpls_prfx=bgp_vpls_prfx, **kwargs)
