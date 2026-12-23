"""RouterOS CLI command ``/interface/pppoe-server/enable``.

Built-in ``enable`` verb for menu ``/interface/pppoe-server``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/pppoe-server/enable'
__all__ = ['enable']


@_command(__routeros_path__)
def enable(*args: _Any, name: _Any = None, user: _Any = None, service: _Any = None, mtu: _Any = None, mru: _Any = None, remote_address: _Any = None, encoding: _Any = None, uptime: _Any = None, interface: _Any = None, vid: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/pppoe-server/enable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, user=user, service=service, mtu=mtu, mru=mru, remote_address=remote_address, encoding=encoding, uptime=uptime, interface=interface, vid=vid, **kwargs)
