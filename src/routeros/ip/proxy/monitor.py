"""RouterOS CLI command ``/ip/proxy/monitor``.

Shows the state and the counters of the web proxy. Add once for a single reading, for example /ip/proxy/monitor once. For an overview, see Web Proxy.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/proxy/monitor'
__all__ = ['monitor']


@_command(__routeros_path__)
def monitor(*args: _Any, status: _Any = None, uptime: _Any = None, client_connections: _Any = None, server_connections: _Any = None, requests: _Any = None, hits: _Any = None, cache_used: _Any = None, total_ram_used: _Any = None, received_from_servers: _Any = None, sent_to_clients: _Any = None, hits_sent_to_clients: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/proxy/monitor``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, status=status, uptime=uptime, client_connections=client_connections, server_connections=server_connections, requests=requests, hits=hits, cache_used=cache_used, total_ram_used=total_ram_used, received_from_servers=received_from_servers, sent_to_clients=sent_to_clients, hits_sent_to_clients=hits_sent_to_clients, **kwargs)
