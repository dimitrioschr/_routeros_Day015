"""RouterOS CLI command ``/interface/ethernet/switch/egress-vlan-tag/disable``.

Built-in ``disable`` verb for menu ``/interface/ethernet/switch/egress-vlan-tag``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/ethernet/switch/egress-vlan-tag/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, vlan_id: _Any = None, tagged_ports: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/ethernet/switch/egress-vlan-tag/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, vlan_id=vlan_id, tagged_ports=tagged_ports, **kwargs)
