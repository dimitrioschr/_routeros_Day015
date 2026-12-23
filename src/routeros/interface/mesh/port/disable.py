"""RouterOS CLI command ``/interface/mesh/port/disable``.

Built-in ``disable`` verb for menu ``/interface/mesh/port``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/mesh/port/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, interface: _Any = None, mesh: _Any = None, path_cost: _Any = None, hello_interval: _Any = None, port_type: _Any = None, active_port_type: _Any = None, dr_address: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/mesh/port/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, interface=interface, mesh=mesh, path_cost=path_cost, hello_interval=hello_interval, port_type=port_type, active_port_type=active_port_type, dr_address=dr_address, **kwargs)
