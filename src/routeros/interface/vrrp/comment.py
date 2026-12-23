"""RouterOS CLI command ``/interface/vrrp/comment``.

Built-in ``comment`` verb for menu ``/interface/vrrp``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/vrrp/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, name: _Any = None, arp: _Any = None, arp_timeout: _Any = None, interface: _Any = None, group_master: _Any = None, group_authority: _Any = None, vrid: _Any = None, priority: _Any = None, interval: _Any = None, preemption_mode: _Any = None, authentication: _Any = None, password: _Any = None, on_backup: _Any = None, on_master: _Any = None, on_fail: _Any = None, version: _Any = None, v3_protocol: _Any = None, v3_checksum_as_v2: _Any = None, sync_connection_tracking: _Any = None, remote_address: _Any = None, connection_tracking_mode: _Any = None, connection_tracking_port: _Any = None, mtu: _Any = None, mac_address: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/vrrp/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, arp=arp, arp_timeout=arp_timeout, interface=interface, group_master=group_master, group_authority=group_authority, vrid=vrid, priority=priority, interval=interval, preemption_mode=preemption_mode, authentication=authentication, password=password, on_backup=on_backup, on_master=on_master, on_fail=on_fail, version=version, v3_protocol=v3_protocol, v3_checksum_as_v2=v3_checksum_as_v2, sync_connection_tracking=sync_connection_tracking, remote_address=remote_address, connection_tracking_mode=connection_tracking_mode, connection_tracking_port=connection_tracking_port, mtu=mtu, mac_address=mac_address, **kwargs)
