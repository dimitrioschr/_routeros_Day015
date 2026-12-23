"""RouterOS CLI command ``/tool/romon/discover``.

Discover the routers reachable through the RoMON overlay network. The table refreshes continuously (stop with q); duration stops after the given time.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'tool/romon/discover'
__all__ = ['discover']


@_command(__routeros_path__)
def discover(*args: _Any, address: _Any = None, cost: _Any = None, hops: _Any = None, path: _Any = None, l2mtu: _Any = None, identity: _Any = None, version: _Any = None, board: _Any = None, uptime: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/tool/romon/discover``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, address=address, cost=cost, hops=hops, path=path, l2mtu=l2mtu, identity=identity, version=version, board=board, uptime=uptime, **kwargs)
