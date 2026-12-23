"""RouterOS CLI command ``/ipv6/dhcp-relay/monitor``.

Shows the counters of a DHCPv6 relay.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ipv6/dhcp-relay/monitor'
__all__ = ['monitor']


@_command(__routeros_path__)
def monitor(*args: _Any, requests: _Any = None, responses: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ipv6/dhcp-relay/monitor``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, requests=requests, responses=responses, **kwargs)
