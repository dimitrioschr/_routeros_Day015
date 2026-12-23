"""RouterOS CLI command ``/interface/bridge/settings/comment``.

Built-in ``comment`` verb for menu ``/interface/bridge/settings``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/bridge/settings/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, use_ip_firewall: _Any = None, use_ip_firewall_for_vlan: _Any = None, use_ip_firewall_for_pppoe: _Any = None, allow_fast_path: _Any = None, bridge_fast_path_active: _Any = None, bridge_fast_path_packets: _Any = None, bridge_fast_path_bytes: _Any = None, bridge_fast_forward_packets: _Any = None, bridge_fast_forward_bytes: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/bridge/settings/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, use_ip_firewall=use_ip_firewall, use_ip_firewall_for_vlan=use_ip_firewall_for_vlan, use_ip_firewall_for_pppoe=use_ip_firewall_for_pppoe, allow_fast_path=allow_fast_path, bridge_fast_path_active=bridge_fast_path_active, bridge_fast_path_packets=bridge_fast_path_packets, bridge_fast_path_bytes=bridge_fast_path_bytes, bridge_fast_forward_packets=bridge_fast_forward_packets, bridge_fast_forward_bytes=bridge_fast_forward_bytes, **kwargs)
