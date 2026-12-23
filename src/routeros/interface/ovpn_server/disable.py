"""RouterOS CLI command ``/interface/ovpn-server/disable``.

Built-in ``disable`` verb for menu ``/interface/ovpn-server``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/ovpn-server/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, name: _Any = None, user: _Any = None, mtu: _Any = None, client_address: _Any = None, uptime: _Any = None, encoding: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/ovpn-server/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, user=user, mtu=mtu, client_address=client_address, uptime=uptime, encoding=encoding, **kwargs)
