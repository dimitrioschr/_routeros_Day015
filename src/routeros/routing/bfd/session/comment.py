"""RouterOS CLI command ``/routing/bfd/session/comment``.

Built-in ``comment`` verb for menu ``/routing/bfd/session``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'routing/bfd/session/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, multihop: _Any = None, vrf: _Any = None, remote_address: _Any = None, local_address: _Any = None, state: _Any = None, state_changes: _Any = None, uptime: _Any = None, desired_tx_interval: _Any = None, actual_tx_interval: _Any = None, required_min_rx: _Any = None, remote_min_rx: _Any = None, remote_min_tx: _Any = None, multiplier: _Any = None, hold_time: _Any = None, packets_rx: _Any = None, packets_tx: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/routing/bfd/session/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, multihop=multihop, vrf=vrf, remote_address=remote_address, local_address=local_address, state=state, state_changes=state_changes, uptime=uptime, desired_tx_interval=desired_tx_interval, actual_tx_interval=actual_tx_interval, required_min_rx=required_min_rx, remote_min_rx=remote_min_rx, remote_min_tx=remote_min_tx, multiplier=multiplier, hold_time=hold_time, packets_rx=packets_rx, packets_tx=packets_tx, **kwargs)
