"""RouterOS CLI command ``/tool/bandwidth-server/session/comment``.

Built-in ``comment`` verb for menu ``/tool/bandwidth-server/session``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'tool/bandwidth-server/session/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, client: _Any = None, protocol: _Any = None, direction: _Any = None, user: _Any = None, random_data: _Any = None, tx_current: _Any = None, tx_10_second_average: _Any = None, tx_total_average: _Any = None, rx_current: _Any = None, rx_10_second_average: _Any = None, rx_total_average: _Any = None, lost_packets: _Any = None, tx_size: _Any = None, rx_size: _Any = None, tcp_connection_count: _Any = None, local_tx_speed: _Any = None, remote_tx_speed: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/tool/bandwidth-server/session/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, client=client, protocol=protocol, direction=direction, user=user, random_data=random_data, tx_current=tx_current, tx_10_second_average=tx_10_second_average, tx_total_average=tx_total_average, rx_current=rx_current, rx_10_second_average=rx_10_second_average, rx_total_average=rx_total_average, lost_packets=lost_packets, tx_size=tx_size, rx_size=rx_size, tcp_connection_count=tcp_connection_count, local_tx_speed=local_tx_speed, remote_tx_speed=remote_tx_speed, **kwargs)
