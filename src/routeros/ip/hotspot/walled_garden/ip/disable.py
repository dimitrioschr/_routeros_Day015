"""RouterOS CLI command ``/ip/hotspot/walled-garden/ip/disable``.

Built-in ``disable`` verb for menu ``/ip/hotspot/walled-garden/ip``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/hotspot/walled-garden/ip/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, server: _Any = None, src_address: _Any = None, dst_address: _Any = None, dst_host: _Any = None, protocol: _Any = None, dst_port: _Any = None, src_address_list: _Any = None, dst_address_list: _Any = None, action: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/hotspot/walled-garden/ip/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, server=server, src_address=src_address, dst_address=dst_address, dst_host=dst_host, protocol=protocol, dst_port=dst_port, src_address_list=src_address_list, dst_address_list=dst_address_list, action=action, **kwargs)
