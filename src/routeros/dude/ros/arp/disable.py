"""RouterOS CLI command ``/dude/ros/arp/disable``.

Built-in ``disable`` verb for menu ``/dude/ros/arp``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'dude/ros/arp/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, device: _Any = None, address: _Any = None, mac_address: _Any = None, interface: _Any = None, published: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/dude/ros/arp/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, device=device, address=address, mac_address=mac_address, interface=interface, published=published, **kwargs)
