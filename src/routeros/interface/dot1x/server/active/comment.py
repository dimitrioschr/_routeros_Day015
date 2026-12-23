"""RouterOS CLI command ``/interface/dot1x/server/active/comment``.

Built-in ``comment`` verb for menu ``/interface/dot1x/server/active``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/dot1x/server/active/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, interface: _Any = None, username: _Any = None, client_mac: _Any = None, session_id: _Any = None, vlan_id: _Any = None, auth_info: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/dot1x/server/active/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, interface=interface, username=username, client_mac=client_mac, session_id=session_id, vlan_id=vlan_id, auth_info=auth_info, **kwargs)
