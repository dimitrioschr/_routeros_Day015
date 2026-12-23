"""RouterOS CLI command ``/ip/dhcp-relay/reset-counters``.

Resets the request and response counters of all DHCP relays.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/dhcp-relay/reset-counters'
__all__ = ['reset_counters']


@_command(__routeros_path__)
def reset_counters(*args: _Any, name: _Any = None, interface: _Any = None, dhcp_server_vrf: _Any = None, dhcp_server: _Any = None, delay_threshold: _Any = None, local_address: _Any = None, add_relay_info: _Any = None, relay_info_remote_id: _Any = None, local_address_as_src_ip: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/dhcp-relay/reset-counters``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, interface=interface, dhcp_server_vrf=dhcp_server_vrf, dhcp_server=dhcp_server, delay_threshold=delay_threshold, local_address=local_address, add_relay_info=add_relay_info, relay_info_remote_id=relay_info_remote_id, local_address_as_src_ip=local_address_as_src_ip, **kwargs)
