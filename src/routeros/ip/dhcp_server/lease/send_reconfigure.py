"""RouterOS CLI command ``/ip/dhcp-server/lease/send-reconfigure``.

Sends a Reconfigure (FORCERENEW) message to the client of the lease, which makes the client renew its lease immediately. It works only for clients that got a reconfigure key, which requires use-reconfigure=yes on the...
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/dhcp-server/lease/send-reconfigure'
__all__ = ['send_reconfigure']


@_command(__routeros_path__)
def send_reconfigure(*args: _Any, address: _Any = None, mac_address: _Any = None, use_src_mac: _Any = None, client_id: _Any = None, rate_limit: _Any = None, routes: _Any = None, insert_queue_before: _Any = None, parent_queue: _Any = None, queue_type: _Any = None, address_lists: _Any = None, server: _Any = None, block_access: _Any = None, allow_dual_stack_queue: _Any = None, lease_time: _Any = None, always_broadcast: _Any = None, dhcp_option: _Any = None, dhcp_option_set: _Any = None, agent_circuit_id: _Any = None, agent_remote_id: _Any = None, status: _Any = None, expires_after: _Any = None, last_seen: _Any = None, age: _Any = None, active_address: _Any = None, active_mac_address: _Any = None, active_client_id: _Any = None, active_server: _Any = None, active_agent_circuit_id: _Any = None, active_agent_remote_id: _Any = None, active_agent_circuit_id_ascii: _Any = None, active_agent_remote_id_ascii: _Any = None, host_name: _Any = None, class_id: _Any = None, src_mac_address: _Any = None, reconfigure_key: _Any = None, reconfigure_last_sent: _Any = None, reconfigure_status: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/dhcp-server/lease/send-reconfigure``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, address=address, mac_address=mac_address, use_src_mac=use_src_mac, client_id=client_id, rate_limit=rate_limit, routes=routes, insert_queue_before=insert_queue_before, parent_queue=parent_queue, queue_type=queue_type, address_lists=address_lists, server=server, block_access=block_access, allow_dual_stack_queue=allow_dual_stack_queue, lease_time=lease_time, always_broadcast=always_broadcast, dhcp_option=dhcp_option, dhcp_option_set=dhcp_option_set, agent_circuit_id=agent_circuit_id, agent_remote_id=agent_remote_id, status=status, expires_after=expires_after, last_seen=last_seen, age=age, active_address=active_address, active_mac_address=active_mac_address, active_client_id=active_client_id, active_server=active_server, active_agent_circuit_id=active_agent_circuit_id, active_agent_remote_id=active_agent_remote_id, active_agent_circuit_id_ascii=active_agent_circuit_id_ascii, active_agent_remote_id_ascii=active_agent_remote_id_ascii, host_name=host_name, class_id=class_id, src_mac_address=src_mac_address, reconfigure_key=reconfigure_key, reconfigure_last_sent=reconfigure_last_sent, reconfigure_status=reconfigure_status, **kwargs)
