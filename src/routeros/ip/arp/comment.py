"""RouterOS CLI command ``/ip/arp/comment``.

Built-in ``comment`` verb for menu ``/ip/arp``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/arp/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, address: _Any = None, mac_address: _Any = None, interface: _Any = None, published: _Any = None, status: _Any = None, vrf: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/arp/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, address=address, mac_address=mac_address, interface=interface, published=published, status=status, vrf=vrf, **kwargs)
