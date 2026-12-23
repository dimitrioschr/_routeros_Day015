"""RouterOS CLI command ``/ip/dhcp-server/setup``.

Interactive setup that creates an IP pool, a DHCP network and a DHCP server in one step. It asks for each value in turn, and suggests the network, gateway and address range from the address of the interface and the...
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/dhcp-server/setup'
__all__ = ['setup']


@_command(__routeros_path__)
def setup(*args: _Any, interface: _Any = None, network: _Any = None, gateway: _Any = None, relay: _Any = None, ippool: _Any = None, send_dns: _Any = None, dns_servers: _Any = None, lease_time: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/dhcp-server/setup``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, interface=interface, network=network, gateway=gateway, relay=relay, ippool=ippool, send_dns=send_dns, dns_servers=dns_servers, lease_time=lease_time, **kwargs)
