"""RouterOS CLI command ``/ipv6/dhcp-server/binding/send-reconfigure``.

Sends a Reconfigure message to the client of the binding, which makes the client renew immediately. Requires use-reconfigure=yes on the server and a client that accepts Reconfigure messages, for example a RouterOS...
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ipv6/dhcp-server/binding/send-reconfigure'
__all__ = ['send_reconfigure']


@_command(__routeros_path__)
def send_reconfigure(*args: _Any, address: _Any = None, duid: _Any = None, iaid: _Any = None, ia_type: _Any = None, server: _Any = None, life_time: _Any = None, prefix_pool: _Any = None, dhcp_option: _Any = None, rate_limit: _Any = None, allow_dual_stack_queue: _Any = None, address_lists: _Any = None, insert_queue_before: _Any = None, parent_queue: _Any = None, queue_type: _Any = None, active_server: _Any = None, status: _Any = None, expires_after: _Any = None, last_seen: _Any = None, client_address: _Any = None, reconfigure_key: _Any = None, reconfigure_last_sent: _Any = None, reconfigure_status: _Any = None, fqdn: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ipv6/dhcp-server/binding/send-reconfigure``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, address=address, duid=duid, iaid=iaid, ia_type=ia_type, server=server, life_time=life_time, prefix_pool=prefix_pool, dhcp_option=dhcp_option, rate_limit=rate_limit, allow_dual_stack_queue=allow_dual_stack_queue, address_lists=address_lists, insert_queue_before=insert_queue_before, parent_queue=parent_queue, queue_type=queue_type, active_server=active_server, status=status, expires_after=expires_after, last_seen=last_seen, client_address=client_address, reconfigure_key=reconfigure_key, reconfigure_last_sent=reconfigure_last_sent, reconfigure_status=reconfigure_status, fqdn=fqdn, **kwargs)
