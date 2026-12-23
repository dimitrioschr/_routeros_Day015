"""RouterOS CLI command ``/interface/ethernet/switch/vlan/comment``.

Built-in ``comment`` verb for menu ``/interface/ethernet/switch/vlan``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/ethernet/switch/vlan/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, vlan_id: _Any = None, ports: _Any = None, svl: _Any = None, learn: _Any = None, flood: _Any = None, ingress_mirror: _Any = None, qos_group: _Any = None, switch: _Any = None, independent_learning: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/ethernet/switch/vlan/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, vlan_id=vlan_id, ports=ports, svl=svl, learn=learn, flood=flood, ingress_mirror=ingress_mirror, qos_group=qos_group, switch=switch, independent_learning=independent_learning, **kwargs)
