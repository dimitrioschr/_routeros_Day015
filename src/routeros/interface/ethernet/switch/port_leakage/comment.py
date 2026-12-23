"""RouterOS CLI command ``/interface/ethernet/switch/port-leakage/comment``.

Built-in ``comment`` verb for menu ``/interface/ethernet/switch/port-leakage``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/ethernet/switch/port-leakage/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, ports: _Any = None, type: _Any = None, forwarding_type: _Any = None, traffic_type: _Any = None, registration_status: _Any = None, protocol_type: _Any = None, flow_id: _Any = None, mac_profile: _Any = None, port_profile: _Any = None, vlan_profile: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/ethernet/switch/port-leakage/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, ports=ports, type=type, forwarding_type=forwarding_type, traffic_type=traffic_type, registration_status=registration_status, protocol_type=protocol_type, flow_id=flow_id, mac_profile=mac_profile, port_profile=port_profile, vlan_profile=vlan_profile, **kwargs)
