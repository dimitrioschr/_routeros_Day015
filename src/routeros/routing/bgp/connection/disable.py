"""RouterOS CLI command ``/routing/bgp/connection/disable``.

Built-in ``disable`` verb for menu ``/routing/bgp/connection``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'routing/bgp/connection/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, name: _Any = None, instance: _Any = None, remote_address: _Any = None, remote_port: _Any = None, remote_as: _Any = None, remote_ttl: _Any = None, remote_allowed_as: _Any = None, local_address: _Any = None, local_port: _Any = None, local_ttl: _Any = None, local_role: _Any = None, tcp_md5_key: _Any = None, connect: _Any = None, listen: _Any = None, routing_table: _Any = None, vrf: _Any = None, templates: _Any = None, as_: _Any = None, nexthop_choice: _Any = None, multihop: _Any = None, hold_time: _Any = None, keepalive_time: _Any = None, afi: _Any = None, cisco_vpls_nlri_len_fmt: _Any = None, output_remove_private_as: _Any = None, output_as_override: _Any = None, use_bfd: _Any = None, save_to: _Any = None, output_add_path: _Any = None, output_affinity: _Any = None, output_redistribute: _Any = None, output_filter_select: _Any = None, output_filter_chain: _Any = None, output_network: _Any = None, output_network_blackhole: _Any = None, output_default_originate: _Any = None, output_default_prepend: _Any = None, output_no_client_to_client_reflection: _Any = None, output_no_early_cut: _Any = None, output_keep_sent_attributes: _Any = None, input_add_path: _Any = None, input_attr_error_handling: _Any = None, input_affinity: _Any = None, input_filter: _Any = None, input_filter_nlri: _Any = None, input_allow_as: _Any = None, input_accept_nlri: _Any = None, input_filter_communities: _Any = None, input_filter_ext_communities: _Any = None, input_filter_large_communities: _Any = None, input_accept_communities: _Any = None, input_accept_ext_communities: _Any = None, input_accept_large_communities: _Any = None, input_filter_unknown: _Any = None, input_limit_process_routes_ipv4: _Any = None, input_limit_process_routes_ipv6: _Any = None, local_default_address: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/routing/bgp/connection/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, instance=instance, remote_address=remote_address, remote_port=remote_port, remote_as=remote_as, remote_ttl=remote_ttl, remote_allowed_as=remote_allowed_as, local_address=local_address, local_port=local_port, local_ttl=local_ttl, local_role=local_role, tcp_md5_key=tcp_md5_key, connect=connect, listen=listen, routing_table=routing_table, vrf=vrf, templates=templates, as_=as_, nexthop_choice=nexthop_choice, multihop=multihop, hold_time=hold_time, keepalive_time=keepalive_time, afi=afi, cisco_vpls_nlri_len_fmt=cisco_vpls_nlri_len_fmt, output_remove_private_as=output_remove_private_as, output_as_override=output_as_override, use_bfd=use_bfd, save_to=save_to, output_add_path=output_add_path, output_affinity=output_affinity, output_redistribute=output_redistribute, output_filter_select=output_filter_select, output_filter_chain=output_filter_chain, output_network=output_network, output_network_blackhole=output_network_blackhole, output_default_originate=output_default_originate, output_default_prepend=output_default_prepend, output_no_client_to_client_reflection=output_no_client_to_client_reflection, output_no_early_cut=output_no_early_cut, output_keep_sent_attributes=output_keep_sent_attributes, input_add_path=input_add_path, input_attr_error_handling=input_attr_error_handling, input_affinity=input_affinity, input_filter=input_filter, input_filter_nlri=input_filter_nlri, input_allow_as=input_allow_as, input_accept_nlri=input_accept_nlri, input_filter_communities=input_filter_communities, input_filter_ext_communities=input_filter_ext_communities, input_filter_large_communities=input_filter_large_communities, input_accept_communities=input_accept_communities, input_accept_ext_communities=input_accept_ext_communities, input_accept_large_communities=input_accept_large_communities, input_filter_unknown=input_filter_unknown, input_limit_process_routes_ipv4=input_limit_process_routes_ipv4, input_limit_process_routes_ipv6=input_limit_process_routes_ipv6, local_default_address=local_default_address, **kwargs)
