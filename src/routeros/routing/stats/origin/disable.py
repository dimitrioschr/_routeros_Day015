"""RouterOS CLI command ``/routing/stats/origin/disable``.

Built-in ``disable`` verb for menu ``/routing/stats/origin``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'routing/stats/origin/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, name: _Any = None, type: _Any = None, instance_id: _Any = None, dealer_id: _Any = None, publisher_idx: _Any = None, route_type: _Any = None, pid: _Any = None, route_count: _Any = None, in_policy: _Any = None, update_in_policy: _Any = None, total_route_count: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/routing/stats/origin/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, type=type, instance_id=instance_id, dealer_id=dealer_id, publisher_idx=publisher_idx, route_type=route_type, pid=pid, route_count=route_count, in_policy=in_policy, update_in_policy=update_in_policy, total_route_count=total_route_count, **kwargs)
