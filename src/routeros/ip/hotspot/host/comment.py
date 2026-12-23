"""RouterOS CLI command ``/ip/hotspot/host/comment``.

Built-in ``comment`` verb for menu ``/ip/hotspot/host``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/hotspot/host/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, mac_address: _Any = None, address: _Any = None, to_address: _Any = None, server: _Any = None, uptime: _Any = None, idle_time: _Any = None, idle_timeout: _Any = None, keepalive_timeout: _Any = None, host_dead_time: _Any = None, bridge_port: _Any = None, vlan_id: _Any = None, http_proxy: _Any = None, bytes_in: _Any = None, bytes_out: _Any = None, packets_in: _Any = None, packets_out: _Any = None, found_by: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/hotspot/host/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, mac_address=mac_address, address=address, to_address=to_address, server=server, uptime=uptime, idle_time=idle_time, idle_timeout=idle_timeout, keepalive_timeout=keepalive_timeout, host_dead_time=host_dead_time, bridge_port=bridge_port, vlan_id=vlan_id, http_proxy=http_proxy, bytes_in=bytes_in, bytes_out=bytes_out, packets_in=packets_in, packets_out=packets_out, found_by=found_by, **kwargs)
