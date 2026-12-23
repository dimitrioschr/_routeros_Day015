"""RouterOS CLI command ``/ipv6/neighbor/disable``.

Built-in ``disable`` verb for menu ``/ipv6/neighbor``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ipv6/neighbor/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, address: _Any = None, interface: _Any = None, mac_address: _Any = None, status: _Any = None, vrf: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ipv6/neighbor/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, address=address, interface=interface, mac_address=mac_address, status=status, vrf=vrf, **kwargs)
