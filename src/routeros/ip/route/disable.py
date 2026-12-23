"""RouterOS CLI command ``/ip/route/disable``.

Built-in ``disable`` verb for menu ``/ip/route``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/route/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, dst_address: _Any = None, routing_table: _Any = None, pref_src: _Any = None, gateway: _Any = None, blackhole: _Any = None, check_gateway: _Any = None, distance: _Any = None, scope: _Any = None, target_scope: _Any = None, vrf_interface: _Any = None, suppress_hw_offload: _Any = None, immediate_gw: _Any = None, local_address: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/route/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, dst_address=dst_address, routing_table=routing_table, pref_src=pref_src, gateway=gateway, blackhole=blackhole, check_gateway=check_gateway, distance=distance, scope=scope, target_scope=target_scope, vrf_interface=vrf_interface, suppress_hw_offload=suppress_hw_offload, immediate_gw=immediate_gw, local_address=local_address, **kwargs)
