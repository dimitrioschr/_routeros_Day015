"""RouterOS CLI command ``/interface/vxlan/vteps/disable``.

Built-in ``disable`` verb for menu ``/interface/vxlan/vteps``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/vxlan/vteps/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, interface: _Any = None, remote_ip: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/vxlan/vteps/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, interface=interface, remote_ip=remote_ip, **kwargs)
