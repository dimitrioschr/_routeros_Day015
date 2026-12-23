"""RouterOS CLI command ``/ip/hotspot/ip-binding/disable``.

Built-in ``disable`` verb for menu ``/ip/hotspot/ip-binding``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/hotspot/ip-binding/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, mac_address: _Any = None, address: _Any = None, to_address: _Any = None, server: _Any = None, type: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/hotspot/ip-binding/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, mac_address=mac_address, address=address, to_address=to_address, server=server, type=type, **kwargs)
