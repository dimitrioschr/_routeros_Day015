"""RouterOS CLI command ``/ipv6/dhcp-relay/reset-counters``.

Resets the request and response counters of all DHCPv6 relays.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ipv6/dhcp-relay/reset-counters'
__all__ = ['reset_counters']


@_command(__routeros_path__)
def reset_counters(*args: _Any, name: _Any = None, interface: _Any = None, dhcp_server: _Any = None, dhcp_options: _Any = None, link_address: _Any = None, delay_threshold: _Any = None, store_relayed_bindings: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ipv6/dhcp-relay/reset-counters``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, interface=interface, dhcp_server=dhcp_server, dhcp_options=dhcp_options, link_address=link_address, delay_threshold=delay_threshold, store_relayed_bindings=store_relayed_bindings, **kwargs)
