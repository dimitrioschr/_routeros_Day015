"""RouterOS CLI command ``/interface/ethernet/switch/unicast-fdb/disable``.

Built-in ``disable`` verb for menu ``/interface/ethernet/switch/unicast-fdb``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/ethernet/switch/unicast-fdb/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, mac_address: _Any = None, port: _Any = None, vlan_id: _Any = None, action: _Any = None, mirror: _Any = None, isolation_profile: _Any = None, svl: _Any = None, qos_group: _Any = None, age: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/ethernet/switch/unicast-fdb/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, mac_address=mac_address, port=port, vlan_id=vlan_id, action=action, mirror=mirror, isolation_profile=isolation_profile, svl=svl, qos_group=qos_group, age=age, **kwargs)
