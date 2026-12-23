"""RouterOS CLI command ``/interface/veth/disable``.

Built-in ``disable`` verb for menu ``/interface/veth``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/veth/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, name: _Any = None, mac_address: _Any = None, container_mac_address: _Any = None, address: _Any = None, gateway: _Any = None, gateway6: _Any = None, dhcp: _Any = None, dhcp_address: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/veth/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, mac_address=mac_address, container_mac_address=container_mac_address, address=address, gateway=gateway, gateway6=gateway6, dhcp=dhcp, dhcp_address=dhcp_address, **kwargs)
