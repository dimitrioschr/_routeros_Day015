"""RouterOS CLI command ``/interface/ethernet/switch/multicast-fdb/comment``.

Built-in ``comment`` verb for menu ``/interface/ethernet/switch/multicast-fdb``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/ethernet/switch/multicast-fdb/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, address: _Any = None, ports: _Any = None, vlan_id: _Any = None, svl: _Any = None, bypass_vlan_filter: _Any = None, qos_group: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/ethernet/switch/multicast-fdb/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, address=address, ports=ports, vlan_id=vlan_id, svl=svl, bypass_vlan_filter=bypass_vlan_filter, qos_group=qos_group, **kwargs)
