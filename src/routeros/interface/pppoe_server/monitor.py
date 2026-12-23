"""RouterOS CLI command ``/interface/pppoe-server/monitor``.

RouterOS command reference for /interface/pppoe-server/monitor.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/pppoe-server/monitor'
__all__ = ['monitor']


@_command(__routeros_path__)
def monitor(*args: _Any, status: _Any = None, uptime: _Any = None, user: _Any = None, caller_id: _Any = None, encoding: _Any = None, service: _Any = None, interface: _Any = None, mtu: _Any = None, mru: _Any = None, local_address: _Any = None, remote_address: _Any = None, local_ipv6_address: _Any = None, remote_ipv6_address: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/pppoe-server/monitor``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, status=status, uptime=uptime, user=user, caller_id=caller_id, encoding=encoding, service=service, interface=interface, mtu=mtu, mru=mru, local_address=local_address, remote_address=remote_address, local_ipv6_address=local_ipv6_address, remote_ipv6_address=remote_ipv6_address, **kwargs)
