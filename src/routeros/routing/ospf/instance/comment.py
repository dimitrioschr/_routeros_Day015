"""RouterOS CLI command ``/routing/ospf/instance/comment``.

Built-in ``comment`` verb for menu ``/routing/ospf/instance``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'routing/ospf/instance/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, name: _Any = None, version: _Any = None, vrf: _Any = None, router_id: _Any = None, out_filter_select: _Any = None, out_filter_chain: _Any = None, originate_default: _Any = None, in_filter_chain: _Any = None, routing_table: _Any = None, mpls_te_address: _Any = None, mpls_te_area: _Any = None, domain_id: _Any = None, domain_tag: _Any = None, use_dn: _Any = None, redistribute: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/routing/ospf/instance/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, version=version, vrf=vrf, router_id=router_id, out_filter_select=out_filter_select, out_filter_chain=out_filter_chain, originate_default=originate_default, in_filter_chain=in_filter_chain, routing_table=routing_table, mpls_te_address=mpls_te_address, mpls_te_area=mpls_te_area, domain_id=domain_id, domain_tag=domain_tag, use_dn=use_dn, redistribute=redistribute, **kwargs)
