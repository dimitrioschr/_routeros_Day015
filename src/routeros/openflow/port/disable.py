"""RouterOS CLI command ``/openflow/port/disable``.

Built-in ``disable`` verb for menu ``/openflow/port``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'openflow/port/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, interface: _Any = None, switch: _Any = None, port_id: _Any = None, tx_bytes: _Any = None, tx_packets: _Any = None, rx_bytes: _Any = None, rx_packets: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/openflow/port/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, interface=interface, switch=switch, port_id=port_id, tx_bytes=tx_bytes, tx_packets=tx_packets, rx_bytes=rx_bytes, rx_packets=rx_packets, **kwargs)
