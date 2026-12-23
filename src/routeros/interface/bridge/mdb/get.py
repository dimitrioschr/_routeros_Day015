"""RouterOS CLI command ``/interface/bridge/mdb/get``.

Built-in ``get`` verb for menu ``/interface/bridge/mdb``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/bridge/mdb/get'
__all__ = ['get']


@_command(__routeros_path__)
def get(*args: _Any, group: _Any = None, interface: _Any = None, bridge: _Any = None, vid: _Any = None, on_interface: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/bridge/mdb/get``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, group=group, interface=interface, bridge=bridge, vid=vid, on_interface=on_interface, **kwargs)
