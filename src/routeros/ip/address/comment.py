"""RouterOS CLI command ``/ip/address/comment``.

Built-in ``comment`` verb for menu ``/ip/address``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/address/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, address: _Any = None, network: _Any = None, netmask: _Any = None, broadcast: _Any = None, interface: _Any = None, actual_interface: _Any = None, vrf: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/address/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, address=address, network=network, netmask=netmask, broadcast=broadcast, interface=interface, actual_interface=actual_interface, vrf=vrf, **kwargs)
