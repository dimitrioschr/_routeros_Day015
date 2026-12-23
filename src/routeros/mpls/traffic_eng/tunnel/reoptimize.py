"""RouterOS CLI command ``/mpls/traffic-eng/tunnel/reoptimize``.

Starts CSPF path recalculation on the head-end router without waiting for reoptimize-interval of the path: a tunnel moves when CSPF finds a better path for it. The command has no argument to select a tunnel.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'mpls/traffic-eng/tunnel/reoptimize'
__all__ = ['reoptimize']


@_command(__routeros_path__)
def reoptimize(*args: _Any, name: _Any = None, vrf: _Any = None, from_address: _Any = None, to_address: _Any = None, bandwidth: _Any = None, primary_path: _Any = None, secondary_paths: _Any = None, primary_retry_interval: _Any = None, secondary_standby: _Any = None, bandwidth_limit: _Any = None, auto_bandwidth_range: _Any = None, auto_bandwidth_reserve: _Any = None, auto_bandwidth_avg_interval: _Any = None, auto_bandwidth_update_interval: _Any = None, setup_priority: _Any = None, holding_priority: _Any = None, record_route: _Any = None, affinity_include_all: _Any = None, affinity_include_any: _Any = None, affinity_exclude: _Any = None, reoptimize_interval: _Any = None, session: _Any = None, forwarding_on: _Any = None, primary: _Any = None, primary_pending: _Any = None, secondary: _Any = None, secondary_pending: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/mpls/traffic-eng/tunnel/reoptimize``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, vrf=vrf, from_address=from_address, to_address=to_address, bandwidth=bandwidth, primary_path=primary_path, secondary_paths=secondary_paths, primary_retry_interval=primary_retry_interval, secondary_standby=secondary_standby, bandwidth_limit=bandwidth_limit, auto_bandwidth_range=auto_bandwidth_range, auto_bandwidth_reserve=auto_bandwidth_reserve, auto_bandwidth_avg_interval=auto_bandwidth_avg_interval, auto_bandwidth_update_interval=auto_bandwidth_update_interval, setup_priority=setup_priority, holding_priority=holding_priority, record_route=record_route, affinity_include_all=affinity_include_all, affinity_include_any=affinity_include_any, affinity_exclude=affinity_exclude, reoptimize_interval=reoptimize_interval, session=session, forwarding_on=forwarding_on, primary=primary, primary_pending=primary_pending, secondary=secondary, secondary_pending=secondary_pending, **kwargs)
