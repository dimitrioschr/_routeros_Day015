"""RouterOS CLI command ``/interface/vxlan/fdb/disable``.

Built-in ``disable`` verb for menu ``/interface/vxlan/fdb``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/vxlan/fdb/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, remote_ip: _Any = None, mac_address: _Any = None, interface: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/vxlan/fdb/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, remote_ip=remote_ip, mac_address=mac_address, interface=interface, **kwargs)
