"""RouterOS CLI command ``/interface/dot1x/server/comment``.

Built-in ``comment`` verb for menu ``/interface/dot1x/server``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/dot1x/server/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, interface: _Any = None, accounting: _Any = None, interim_update: _Any = None, auth_types: _Any = None, mac_auth_mode: _Any = None, radius_mac_format: _Any = None, reauth_timeout: _Any = None, reauth_period: _Any = None, auth_timeout: _Any = None, retrans_timeout: _Any = None, reject_vlan_id: _Any = None, guest_vlan_id: _Any = None, server_fail_vlan_id: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/dot1x/server/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, interface=interface, accounting=accounting, interim_update=interim_update, auth_types=auth_types, mac_auth_mode=mac_auth_mode, radius_mac_format=radius_mac_format, reauth_timeout=reauth_timeout, reauth_period=reauth_period, auth_timeout=auth_timeout, retrans_timeout=retrans_timeout, reject_vlan_id=reject_vlan_id, guest_vlan_id=guest_vlan_id, server_fail_vlan_id=server_fail_vlan_id, **kwargs)
