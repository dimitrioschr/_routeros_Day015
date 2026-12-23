"""RouterOS CLI command ``/dude/ros/lease/disable``.

Built-in ``disable`` verb for menu ``/dude/ros/lease``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'dude/ros/lease/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, device: _Any = None, address: _Any = None, mac_address: _Any = None, use_src_mac: _Any = None, client_id: _Any = None, rate_limit: _Any = None, insert_queue_before: _Any = None, address_lists: _Any = None, server: _Any = None, block_access: _Any = None, lease_time: _Any = None, always_broadcast: _Any = None, dhcp_option: _Any = None, dhcp_option_set: _Any = None, status: _Any = None, expires_after: _Any = None, last_seen: _Any = None, active_address: _Any = None, active_mac_address: _Any = None, active_client_id: _Any = None, active_server: _Any = None, host_name: _Any = None, src_mac_address: _Any = None, agent_circuit_id: _Any = None, agent_remote_id: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/dude/ros/lease/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, device=device, address=address, mac_address=mac_address, use_src_mac=use_src_mac, client_id=client_id, rate_limit=rate_limit, insert_queue_before=insert_queue_before, address_lists=address_lists, server=server, block_access=block_access, lease_time=lease_time, always_broadcast=always_broadcast, dhcp_option=dhcp_option, dhcp_option_set=dhcp_option_set, status=status, expires_after=expires_after, last_seen=last_seen, active_address=active_address, active_mac_address=active_mac_address, active_client_id=active_client_id, active_server=active_server, host_name=host_name, src_mac_address=src_mac_address, agent_circuit_id=agent_circuit_id, agent_remote_id=agent_remote_id, **kwargs)
