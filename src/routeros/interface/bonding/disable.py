"""RouterOS CLI command ``/interface/bonding/disable``.

Built-in ``disable`` verb for menu ``/interface/bonding``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/bonding/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, name: _Any = None, mtu: _Any = None, forced_mac_address: _Any = None, arp: _Any = None, arp_timeout: _Any = None, slaves: _Any = None, mode: _Any = None, primary: _Any = None, link_monitoring: _Any = None, arp_interval: _Any = None, arp_ip_targets: _Any = None, mii_interval: _Any = None, down_delay: _Any = None, up_delay: _Any = None, lacp_rate: _Any = None, transmit_hash_policy: _Any = None, min_links: _Any = None, mlag_id: _Any = None, lacp_user_key: _Any = None, lacp_mode: _Any = None, lacp_strict: _Any = None, lacp_system_id: _Any = None, lacp_system_priority: _Any = None, esi: _Any = None, mac_address: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/bonding/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, mtu=mtu, forced_mac_address=forced_mac_address, arp=arp, arp_timeout=arp_timeout, slaves=slaves, mode=mode, primary=primary, link_monitoring=link_monitoring, arp_interval=arp_interval, arp_ip_targets=arp_ip_targets, mii_interval=mii_interval, down_delay=down_delay, up_delay=up_delay, lacp_rate=lacp_rate, transmit_hash_policy=transmit_hash_policy, min_links=min_links, mlag_id=mlag_id, lacp_user_key=lacp_user_key, lacp_mode=lacp_mode, lacp_strict=lacp_strict, lacp_system_id=lacp_system_id, lacp_system_priority=lacp_system_priority, esi=esi, mac_address=mac_address, **kwargs)
