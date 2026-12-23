"""RouterOS CLI command ``/interface/vlan/comment``.

Built-in ``comment`` verb for menu ``/interface/vlan``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/vlan/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, name: _Any = None, mtu: _Any = None, forced_mac_address: _Any = None, vlan_id: _Any = None, interface: _Any = None, use_service_tag: _Any = None, mvrp: _Any = None, l3_hw_offloading: _Any = None, arp: _Any = None, arp_timeout: _Any = None, arp_accept: _Any = None, loop_protect: _Any = None, loop_protect_send_interval: _Any = None, loop_protect_disable_time: _Any = None, l2mtu: _Any = None, mac_address: _Any = None, loop_protect_status: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/vlan/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, mtu=mtu, forced_mac_address=forced_mac_address, vlan_id=vlan_id, interface=interface, use_service_tag=use_service_tag, mvrp=mvrp, l3_hw_offloading=l3_hw_offloading, arp=arp, arp_timeout=arp_timeout, arp_accept=arp_accept, loop_protect=loop_protect, loop_protect_send_interval=loop_protect_send_interval, loop_protect_disable_time=loop_protect_disable_time, l2mtu=l2mtu, mac_address=mac_address, loop_protect_status=loop_protect_status, **kwargs)
