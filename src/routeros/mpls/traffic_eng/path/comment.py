"""RouterOS CLI command ``/mpls/traffic-eng/path/comment``.

Built-in ``comment`` verb for menu ``/mpls/traffic-eng/path``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'mpls/traffic-eng/path/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, name: _Any = None, use_cspf: _Any = None, setup_priority: _Any = None, holding_priority: _Any = None, record_route: _Any = None, affinity_include_all: _Any = None, affinity_include_any: _Any = None, affinity_exclude: _Any = None, reoptimize_interval: _Any = None, hops: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/mpls/traffic-eng/path/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, use_cspf=use_cspf, setup_priority=setup_priority, holding_priority=holding_priority, record_route=record_route, affinity_include_all=affinity_include_all, affinity_include_any=affinity_include_any, affinity_exclude=affinity_exclude, reoptimize_interval=reoptimize_interval, hops=hops, **kwargs)
