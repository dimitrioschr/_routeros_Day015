"""RouterOS CLI command ``/ip/traffic-flow/monitor``.

RouterOS command reference for /ip/traffic-flow/monitor.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/traffic-flow/monitor'
__all__ = ['monitor']


@_command(__routeros_path__)
def monitor(*args: _Any, finished_flows: _Any = None, active_flows: _Any = None, unmanaged_packets: _Any = None, unmanaged_bytes: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/traffic-flow/monitor``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, finished_flows=finished_flows, active_flows=active_flows, unmanaged_packets=unmanaged_packets, unmanaged_bytes=unmanaged_bytes, **kwargs)
