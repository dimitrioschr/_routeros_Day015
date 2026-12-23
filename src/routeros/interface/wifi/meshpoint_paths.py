"""RouterOS CLI command ``/interface/wifi/meshpoint-paths``.

RouterOS command reference for /interface/wifi/meshpoint-paths.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/wifi/meshpoint-paths'
__all__ = ['meshpoint_paths']


@_command(__routeros_path__)
def meshpoint_paths(*args: _Any, destination: _Any = None, next_hop: _Any = None, hops: _Any = None, metric: _Any = None, packets_queued: _Any = None, sn: _Any = None, expiration: _Any = None, discovery_timeout: _Any = None, discovery_retries: _Any = None, path_changes: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/wifi/meshpoint-paths``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, destination=destination, next_hop=next_hop, hops=hops, metric=metric, packets_queued=packets_queued, sn=sn, expiration=expiration, discovery_timeout=discovery_timeout, discovery_retries=discovery_retries, path_changes=path_changes, **kwargs)
