"""RouterOS CLI command ``/routing/ospf/interface-template/disable``.

Built-in ``disable`` verb for menu ``/routing/ospf/interface-template``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'routing/ospf/interface-template/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, area: _Any = None, interfaces: _Any = None, instance_id: _Any = None, networks: _Any = None, prefix_list: _Any = None, type: _Any = None, retransmit_interval: _Any = None, transmit_delay: _Any = None, hello_interval: _Any = None, dead_interval: _Any = None, priority: _Any = None, cost: _Any = None, passive: _Any = None, auth: _Any = None, auth_key: _Any = None, auth_id: _Any = None, use_bfd: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/routing/ospf/interface-template/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, area=area, interfaces=interfaces, instance_id=instance_id, networks=networks, prefix_list=prefix_list, type=type, retransmit_interval=retransmit_interval, transmit_delay=transmit_delay, hello_interval=hello_interval, dead_interval=dead_interval, priority=priority, cost=cost, passive=passive, auth=auth, auth_key=auth_key, auth_id=auth_id, use_bfd=use_bfd, **kwargs)
