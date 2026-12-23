"""RouterOS CLI command ``/ipv6/dhcp-server/disable``.

Built-in ``disable`` verb for menu ``/ipv6/dhcp-server``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ipv6/dhcp-server/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, name: _Any = None, interface: _Any = None, prefix_pool: _Any = None, address_pool: _Any = None, lease_time: _Any = None, rapid_commit: _Any = None, use_radius: _Any = None, preference: _Any = None, binding_script: _Any = None, dns_none: _Any = None, dhcp_option: _Any = None, insert_queue_before: _Any = None, parent_queue: _Any = None, route_distance: _Any = None, allow_dual_stack_queue: _Any = None, use_reconfigure: _Any = None, address_lists: _Any = None, add_dns_entries: _Any = None, add_dns_entries_suffix: _Any = None, ignore_ia_na_bindings: _Any = None, duid: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ipv6/dhcp-server/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, interface=interface, prefix_pool=prefix_pool, address_pool=address_pool, lease_time=lease_time, rapid_commit=rapid_commit, use_radius=use_radius, preference=preference, binding_script=binding_script, dns_none=dns_none, dhcp_option=dhcp_option, insert_queue_before=insert_queue_before, parent_queue=parent_queue, route_distance=route_distance, allow_dual_stack_queue=allow_dual_stack_queue, use_reconfigure=use_reconfigure, address_lists=address_lists, add_dns_entries=add_dns_entries, add_dns_entries_suffix=add_dns_entries_suffix, ignore_ia_na_bindings=ignore_ia_na_bindings, duid=duid, **kwargs)
