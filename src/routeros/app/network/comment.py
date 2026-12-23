"""RouterOS CLI command ``/app/network/comment``.

Built-in ``comment`` verb for menu ``/app/network``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'app/network/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, name: _Any = None, allow_outgoing_access: _Any = None, network: _Any = None, ip: _Any = None, status: _Any = None, used_ips: _Any = None, bridge_interface: _Any = None, cmds: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/app/network/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, allow_outgoing_access=allow_outgoing_access, network=network, ip=ip, status=status, used_ips=used_ips, bridge_interface=bridge_interface, cmds=cmds, **kwargs)
