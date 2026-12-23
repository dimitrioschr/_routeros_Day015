"""RouterOS CLI command ``/interface/ethernet/switch/l3hw-settings/advanced/disable``.

Built-in ``disable`` verb for menu ``/interface/ethernet/switch/l3hw-settings/advanced``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/ethernet/switch/l3hw-settings/advanced/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, route_queue_limit_high: _Any = None, route_queue_limit_low: _Any = None, shwp_reset_counter: _Any = None, partial_offload_chunk: _Any = None, route_index_delay_min: _Any = None, route_index_delay_max: _Any = None, neigh_keepalive_interval: _Any = None, neigh_discovery_interval: _Any = None, neigh_discovery_burst_limit: _Any = None, neigh_discovery_burst_delay: _Any = None, neigh_dump_retries: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/ethernet/switch/l3hw-settings/advanced/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, route_queue_limit_high=route_queue_limit_high, route_queue_limit_low=route_queue_limit_low, shwp_reset_counter=shwp_reset_counter, partial_offload_chunk=partial_offload_chunk, route_index_delay_min=route_index_delay_min, route_index_delay_max=route_index_delay_max, neigh_keepalive_interval=neigh_keepalive_interval, neigh_discovery_interval=neigh_discovery_interval, neigh_discovery_burst_limit=neigh_discovery_burst_limit, neigh_discovery_burst_delay=neigh_discovery_burst_delay, neigh_dump_retries=neigh_dump_retries, **kwargs)
