"""RouterOS CLI command ``/interface/bridge/host/disable``.

Built-in ``disable`` verb for menu ``/interface/bridge/host``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/bridge/host/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, mac_address: _Any = None, vid: _Any = None, interface: _Any = None, bridge: _Any = None, on_interface: _Any = None, remote_ip: _Any = None, dhcpv4_ip: _Any = None, dhcpv4_server_id: _Any = None, dhcpv4_status: _Any = None, dhcpv4_expires_after: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/bridge/host/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, mac_address=mac_address, vid=vid, interface=interface, bridge=bridge, on_interface=on_interface, remote_ip=remote_ip, dhcpv4_ip=dhcpv4_ip, dhcpv4_server_id=dhcpv4_server_id, dhcpv4_status=dhcpv4_status, dhcpv4_expires_after=dhcpv4_expires_after, **kwargs)
