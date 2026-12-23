"""RouterOS CLI command ``/routing/ospf/interface/comment``.

Built-in ``comment`` verb for menu ``/routing/ospf/interface``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'routing/ospf/interface/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, interface: _Any = None, address: _Any = None, area: _Any = None, instance_id: _Any = None, type: _Any = None, auth: _Any = None, auth_key: _Any = None, auth_id: _Any = None, cost: _Any = None, priority: _Any = None, passive: _Any = None, use_bfd: _Any = None, retransmit_interval: _Any = None, transmit_delay: _Any = None, hello_interval: _Any = None, dead_interval: _Any = None, vlink_transit_area: _Any = None, vlink_neighbor_id: _Any = None, state: _Any = None, dr: _Any = None, bdr: _Any = None, vlink_remote_address: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/routing/ospf/interface/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, interface=interface, address=address, area=area, instance_id=instance_id, type=type, auth=auth, auth_key=auth_key, auth_id=auth_id, cost=cost, priority=priority, passive=passive, use_bfd=use_bfd, retransmit_interval=retransmit_interval, transmit_delay=transmit_delay, hello_interval=hello_interval, dead_interval=dead_interval, vlink_transit_area=vlink_transit_area, vlink_neighbor_id=vlink_neighbor_id, state=state, dr=dr, bdr=bdr, vlink_remote_address=vlink_remote_address, **kwargs)
