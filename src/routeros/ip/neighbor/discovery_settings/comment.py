"""RouterOS CLI command ``/ip/neighbor/discovery-settings/comment``.

Built-in ``comment`` verb for menu ``/ip/neighbor/discovery-settings``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/neighbor/discovery-settings/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, discover_interface_list: _Any = None, discover_interval: _Any = None, cdp_version: _Any = None, lldp_med: _Any = None, lldp_med_net_policy_vlan: _Any = None, lldp_mac_phy_config: _Any = None, lldp_max_frame_size: _Any = None, lldp_vlan_info: _Any = None, lldp_poe_power: _Any = None, lldp_poe_in_power: _Any = None, lldp_dcbx: _Any = None, protocol: _Any = None, mode: _Any = None, dying_gasp: _Any = None, add_dns_entries: _Any = None, add_dns_entries_suffix: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/neighbor/discovery-settings/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, discover_interface_list=discover_interface_list, discover_interval=discover_interval, cdp_version=cdp_version, lldp_med=lldp_med, lldp_med_net_policy_vlan=lldp_med_net_policy_vlan, lldp_mac_phy_config=lldp_mac_phy_config, lldp_max_frame_size=lldp_max_frame_size, lldp_vlan_info=lldp_vlan_info, lldp_poe_power=lldp_poe_power, lldp_poe_in_power=lldp_poe_in_power, lldp_dcbx=lldp_dcbx, protocol=protocol, mode=mode, dying_gasp=dying_gasp, add_dns_entries=add_dns_entries, add_dns_entries_suffix=add_dns_entries_suffix, **kwargs)
