"""RouterOS CLI command ``/interface/mesh/fdb/disable``.

Built-in ``disable`` verb for menu ``/interface/mesh/fdb``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/mesh/fdb/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, mesh: _Any = None, type: _Any = None, mac_address: _Any = None, on_interface: _Any = None, lifetime: _Any = None, age: _Any = None, metric: _Any = None, seq_number: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/mesh/fdb/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, mesh=mesh, type=type, mac_address=mac_address, on_interface=on_interface, lifetime=lifetime, age=age, metric=metric, seq_number=seq_number, **kwargs)
