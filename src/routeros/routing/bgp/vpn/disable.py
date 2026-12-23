"""RouterOS CLI command ``/routing/bgp/vpn/disable``.

Built-in ``disable`` verb for menu ``/routing/bgp/vpn``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'routing/bgp/vpn/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, name: _Any = None, instance: _Any = None, route_distinguisher: _Any = None, vrf: _Any = None, label_allocation_policy: _Any = None, import_route_targets: _Any = None, export_route_targets: _Any = None, import_filter_chain: _Any = None, export_filter_select: _Any = None, export_filter_chain: _Any = None, export_redistribute: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/routing/bgp/vpn/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, instance=instance, route_distinguisher=route_distinguisher, vrf=vrf, label_allocation_policy=label_allocation_policy, import_route_targets=import_route_targets, export_route_targets=export_route_targets, import_filter_chain=import_filter_chain, export_filter_select=export_filter_select, export_filter_chain=export_filter_chain, export_redistribute=export_redistribute, **kwargs)
