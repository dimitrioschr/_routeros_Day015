"""RouterOS CLI command ``/ip/dhcp-server/disable``.

Built-in ``disable`` verb for menu ``/ip/dhcp-server``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/dhcp-server/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, name: _Any = None, interface: _Any = None, relay: _Any = None, lease_time: _Any = None, address_pool: _Any = None, dynamic_lease_identifiers: _Any = None, bootp_support: _Any = None, bootp_lease_time: _Any = None, delay_threshold: _Any = None, server_address: _Any = None, add_arp: _Any = None, add_dns_entries: _Any = None, add_dns_entries_suffix: _Any = None, authoritative: _Any = None, always_broadcast: _Any = None, use_radius: _Any = None, client_mac_limit: _Any = None, conflict_detection: _Any = None, use_framed_as_classless: _Any = None, use_reconfigure: _Any = None, lease_script: _Any = None, insert_queue_before: _Any = None, parent_queue: _Any = None, dhcp_option_set: _Any = None, address_lists: _Any = None, allow_dual_stack_queue: _Any = None, support_broadband_tr101: _Any = None, ipv6_only_preferred: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/dhcp-server/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, interface=interface, relay=relay, lease_time=lease_time, address_pool=address_pool, dynamic_lease_identifiers=dynamic_lease_identifiers, bootp_support=bootp_support, bootp_lease_time=bootp_lease_time, delay_threshold=delay_threshold, server_address=server_address, add_arp=add_arp, add_dns_entries=add_dns_entries, add_dns_entries_suffix=add_dns_entries_suffix, authoritative=authoritative, always_broadcast=always_broadcast, use_radius=use_radius, client_mac_limit=client_mac_limit, conflict_detection=conflict_detection, use_framed_as_classless=use_framed_as_classless, use_reconfigure=use_reconfigure, lease_script=lease_script, insert_queue_before=insert_queue_before, parent_queue=parent_queue, dhcp_option_set=dhcp_option_set, address_lists=address_lists, allow_dual_stack_queue=allow_dual_stack_queue, support_broadband_tr101=support_broadband_tr101, ipv6_only_preferred=ipv6_only_preferred, **kwargs)
