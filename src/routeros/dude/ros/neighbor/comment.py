"""RouterOS CLI command ``/dude/ros/neighbor/comment``.

Built-in ``comment`` verb for menu ``/dude/ros/neighbor``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'dude/ros/neighbor/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, device: _Any = None, interface: _Any = None, address: _Any = None, address4: _Any = None, address6: _Any = None, mac_address: _Any = None, identity: _Any = None, platform: _Any = None, version: _Any = None, unpack: _Any = None, age: _Any = None, uptime: _Any = None, software_id: _Any = None, board: _Any = None, ipv6: _Any = None, interface_name: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/dude/ros/neighbor/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, device=device, interface=interface, address=address, address4=address4, address6=address6, mac_address=mac_address, identity=identity, platform=platform, version=version, unpack=unpack, age=age, uptime=uptime, software_id=software_id, board=board, ipv6=ipv6, interface_name=interface_name, **kwargs)
