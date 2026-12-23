"""RouterOS CLI command ``/routing/igmp-proxy/interface/disable``.

Built-in ``disable`` verb for menu ``/routing/igmp-proxy/interface``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'routing/igmp-proxy/interface/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, interface: _Any = None, upstream: _Any = None, threshold: _Any = None, alternative_subnets: _Any = None, robustness: _Any = None, query_interval: _Any = None, query_response_interval: _Any = None, last_member_query_interval: _Any = None, state_querier: _Any = None, state_source_ip_address: _Any = None, state_rx_bytes: _Any = None, state_rx_packets: _Any = None, state_tx_bytes: _Any = None, state_tx_packets: _Any = None, state_robustness: _Any = None, state_query_interval: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/routing/igmp-proxy/interface/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, interface=interface, upstream=upstream, threshold=threshold, alternative_subnets=alternative_subnets, robustness=robustness, query_interval=query_interval, query_response_interval=query_response_interval, last_member_query_interval=last_member_query_interval, state_querier=state_querier, state_source_ip_address=state_source_ip_address, state_rx_bytes=state_rx_bytes, state_rx_packets=state_rx_packets, state_tx_bytes=state_tx_bytes, state_tx_packets=state_tx_packets, state_robustness=state_robustness, state_query_interval=state_query_interval, **kwargs)
