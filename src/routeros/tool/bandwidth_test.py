"""RouterOS CLI command ``/tool/bandwidth-test``.

Runs a bandwidth test against the bandwidth test server of another RouterOS device (/tool/bandwidth-server) and prints the results every second until duration ends or you stop it. The test sends TCP or UDP traffic in...
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'tool/bandwidth-test'
__all__ = ['bandwidth_test']


@_command(__routeros_path__)
def bandwidth_test(*args: _Any, address: _Any = None, protocol: _Any = None, local_udp_tx_size: _Any = None, remote_udp_tx_size: _Any = None, direction: _Any = None, connection_count: _Any = None, local_tx_speed: _Any = None, remote_tx_speed: _Any = None, user: _Any = None, password: _Any = None, duration: _Any = None, random_data: _Any = None, status: _Any = None, tx_current: _Any = None, tx_10_second_average: _Any = None, tx_total_average: _Any = None, rx_current: _Any = None, rx_10_second_average: _Any = None, rx_total_average: _Any = None, lost_packets: _Any = None, tx_size: _Any = None, rx_size: _Any = None, local_cpu_load: _Any = None, remote_cpu_load: _Any = None, tcp_info: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/tool/bandwidth-test``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, address=address, protocol=protocol, local_udp_tx_size=local_udp_tx_size, remote_udp_tx_size=remote_udp_tx_size, direction=direction, connection_count=connection_count, local_tx_speed=local_tx_speed, remote_tx_speed=remote_tx_speed, user=user, password=password, duration=duration, random_data=random_data, status=status, tx_current=tx_current, tx_10_second_average=tx_10_second_average, tx_total_average=tx_total_average, rx_current=rx_current, rx_10_second_average=rx_10_second_average, rx_total_average=rx_total_average, lost_packets=lost_packets, tx_size=tx_size, rx_size=rx_size, local_cpu_load=local_cpu_load, remote_cpu_load=remote_cpu_load, tcp_info=tcp_info, **kwargs)
