"""RouterOS CLI command ``/routing/bgp/instance/comment``.

Built-in ``comment`` verb for menu ``/routing/bgp/instance``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'routing/bgp/instance/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, name: _Any = None, routing_table: _Any = None, vrf: _Any = None, router_id: _Any = None, as_: _Any = None, cluster_id: _Any = None, ignore_as_path_len: _Any = None, multipath: _Any = None, always_compare_med: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/routing/bgp/instance/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, routing_table=routing_table, vrf=vrf, router_id=router_id, as_=as_, cluster_id=cluster_id, ignore_as_path_len=ignore_as_path_len, multipath=multipath, always_compare_med=always_compare_med, **kwargs)
