"""RouterOS CLI command ``/interface/wifi/capsman/remote-cap/disable``.

Built-in ``disable`` verb for menu ``/interface/wifi/capsman/remote-cap``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/wifi/capsman/remote-cap/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, address: _Any = None, identity: _Any = None, board_name: _Any = None, serial: _Any = None, version: _Any = None, base_mac: _Any = None, common_name: _Any = None, state: _Any = None, connected_time: _Any = None, uptime: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/wifi/capsman/remote-cap/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, address=address, identity=identity, board_name=board_name, serial=serial, version=version, base_mac=base_mac, common_name=common_name, state=state, connected_time=connected_time, uptime=uptime, **kwargs)
