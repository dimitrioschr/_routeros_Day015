"""RouterOS CLI command ``/ip/ipsec/active-peers/kill-connections``.

Manually disconnects all remote peers.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/ipsec/active-peers/kill-connections'
__all__ = ['kill_connections']


@_command(__routeros_path__)
def kill_connections(*args: _Any, id: _Any = None, local_address: _Any = None, port: _Any = None, remote_address: _Any = None, state: _Any = None, side: _Any = None, dynamic_address: _Any = None, uptime: _Any = None, last_seen: _Any = None, ph2_total: _Any = None, spii: _Any = None, spir: _Any = None, rx_packets: _Any = None, rx_bytes: _Any = None, tx_packets: _Any = None, tx_bytes: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/ipsec/active-peers/kill-connections``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, id=id, local_address=local_address, port=port, remote_address=remote_address, state=state, side=side, dynamic_address=dynamic_address, uptime=uptime, last_seen=last_seen, ph2_total=ph2_total, spii=spii, spir=spir, rx_packets=rx_packets, rx_bytes=rx_bytes, tx_packets=tx_packets, tx_bytes=tx_bytes, **kwargs)
