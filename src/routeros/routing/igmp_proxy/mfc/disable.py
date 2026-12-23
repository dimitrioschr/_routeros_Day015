"""RouterOS CLI command ``/routing/igmp-proxy/mfc/disable``.

Built-in ``disable`` verb for menu ``/routing/igmp-proxy/mfc``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'routing/igmp-proxy/mfc/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, group: _Any = None, source: _Any = None, upstream_interface: _Any = None, downstream_interfaces: _Any = None, active_downstream_interfaces: _Any = None, bytes: _Any = None, packets: _Any = None, wrong_packets: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/routing/igmp-proxy/mfc/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, group=group, source=source, upstream_interface=upstream_interface, downstream_interfaces=downstream_interfaces, active_downstream_interfaces=active_downstream_interfaces, bytes=bytes, packets=packets, wrong_packets=wrong_packets, **kwargs)
