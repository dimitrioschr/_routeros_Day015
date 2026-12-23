"""RouterOS CLI command ``/interface/ethernet/switch/host/disable``.

Built-in ``disable`` verb for menu ``/interface/ethernet/switch/host``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/ethernet/switch/host/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, switch: _Any = None, mac_address: _Any = None, ports: _Any = None, copy_to_cpu: _Any = None, redirect_to_cpu: _Any = None, drop: _Any = None, mirror: _Any = None, vlan_id: _Any = None, share_vlan_learned: _Any = None, timeout: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/ethernet/switch/host/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, switch=switch, mac_address=mac_address, ports=ports, copy_to_cpu=copy_to_cpu, redirect_to_cpu=redirect_to_cpu, drop=drop, mirror=mirror, vlan_id=vlan_id, share_vlan_learned=share_vlan_learned, timeout=timeout, **kwargs)
