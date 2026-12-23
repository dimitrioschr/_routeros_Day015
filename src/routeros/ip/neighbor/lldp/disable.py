"""RouterOS CLI command ``/ip/neighbor/lldp/disable``.

Built-in ``disable`` verb for menu ``/ip/neighbor/lldp``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/neighbor/lldp/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, interface: _Any = None, address: _Any = None, address4: _Any = None, address6: _Any = None, mac_address: _Any = None, lldp_chassis_id_subtype: _Any = None, lldp_chassis_id: _Any = None, lldp_port_id_subtype: _Any = None, lldp_port_id: _Any = None, lldp_port_description: _Any = None, lldp_system_name: _Any = None, lldp_system_description: _Any = None, lldp_ttl: _Any = None, lldp_system_caps: _Any = None, lldp_system_caps_enabled: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/neighbor/lldp/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, interface=interface, address=address, address4=address4, address6=address6, mac_address=mac_address, lldp_chassis_id_subtype=lldp_chassis_id_subtype, lldp_chassis_id=lldp_chassis_id, lldp_port_id_subtype=lldp_port_id_subtype, lldp_port_id=lldp_port_id, lldp_port_description=lldp_port_description, lldp_system_name=lldp_system_name, lldp_system_description=lldp_system_description, lldp_ttl=lldp_ttl, lldp_system_caps=lldp_system_caps, lldp_system_caps_enabled=lldp_system_caps_enabled, **kwargs)
