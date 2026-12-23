"""RouterOS CLI command ``/ip/hotspot/walled-garden/reset-counters``.

The /ip/hotspot/walled-garden/reset-counters command sets the hits counter of the selected rules to zero.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/hotspot/walled-garden/reset-counters'
__all__ = ['reset_counters']


@_command(__routeros_path__)
def reset_counters(*args: _Any, server: _Any = None, src_address: _Any = None, method: _Any = None, dst_host: _Any = None, dst_port: _Any = None, path: _Any = None, action: _Any = None, dst_address: _Any = None, hits: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/hotspot/walled-garden/reset-counters``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, server=server, src_address=src_address, method=method, dst_host=dst_host, dst_port=dst_port, path=path, action=action, dst_address=dst_address, hits=hits, **kwargs)
