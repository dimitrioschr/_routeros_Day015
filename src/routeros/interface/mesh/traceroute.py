"""RouterOS CLI command ``/interface/mesh/traceroute``.

RouterOS command reference for /interface/mesh/traceroute.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/mesh/traceroute'
__all__ = ['traceroute']


@_command(__routeros_path__)
def traceroute(*args: _Any, mesh: _Any = None, address: _Any = None, hoplimit: _Any = None, time: _Any = None, status: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/mesh/traceroute``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, mesh=mesh, address=address, hoplimit=hoplimit, time=time, status=status, **kwargs)
