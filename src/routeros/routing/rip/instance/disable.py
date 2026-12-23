"""RouterOS CLI command ``/routing/rip/instance/disable``.

Built-in ``disable`` verb for menu ``/routing/rip/instance``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'routing/rip/instance/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, name: _Any = None, vrf: _Any = None, afi: _Any = None, in_filter_chain: _Any = None, out_filter_select: _Any = None, out_filter_chain: _Any = None, redistribute: _Any = None, originate_default: _Any = None, route_timeout: _Any = None, route_gc_timeout: _Any = None, update_interval: _Any = None, routing_table: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/routing/rip/instance/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, vrf=vrf, afi=afi, in_filter_chain=in_filter_chain, out_filter_select=out_filter_select, out_filter_chain=out_filter_chain, redistribute=redistribute, originate_default=originate_default, route_timeout=route_timeout, route_gc_timeout=route_gc_timeout, update_interval=update_interval, routing_table=routing_table, **kwargs)
