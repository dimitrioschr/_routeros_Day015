"""RouterOS CLI command ``/mpls/ldp/interface/disable``.

Built-in ``disable`` verb for menu ``/mpls/ldp/interface``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'mpls/ldp/interface/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, interface: _Any = None, hello_interval: _Any = None, hold_time: _Any = None, transport_addresses: _Any = None, accept_dynamic_neighbors: _Any = None, afi: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/mpls/ldp/interface/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, interface=interface, hello_interval=hello_interval, hold_time=hold_time, transport_addresses=transport_addresses, accept_dynamic_neighbors=accept_dynamic_neighbors, afi=afi, **kwargs)
