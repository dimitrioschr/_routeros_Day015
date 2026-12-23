"""RouterOS CLI command ``/interface/ethernet/switch/protocol-based-vlan/disable``.

Built-in ``disable`` verb for menu ``/interface/ethernet/switch/protocol-based-vlan``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/ethernet/switch/protocol-based-vlan/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, frame_type: _Any = None, protocol: _Any = None, ports: _Any = None, set_service_vid_for: _Any = None, new_service_vid: _Any = None, set_customer_vid_for: _Any = None, new_customer_vid: _Any = None, set_qos_for: _Any = None, qos_group: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/ethernet/switch/protocol-based-vlan/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, frame_type=frame_type, protocol=protocol, ports=ports, set_service_vid_for=set_service_vid_for, new_service_vid=new_service_vid, set_customer_vid_for=set_customer_vid_for, new_customer_vid=new_customer_vid, set_qos_for=set_qos_for, qos_group=qos_group, **kwargs)
