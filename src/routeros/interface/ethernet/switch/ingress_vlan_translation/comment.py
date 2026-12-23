"""RouterOS CLI command ``/interface/ethernet/switch/ingress-vlan-translation/comment``.

Built-in ``comment`` verb for menu ``/interface/ethernet/switch/ingress-vlan-translation``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/ethernet/switch/ingress-vlan-translation/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, protocol: _Any = None, sa_learning: _Any = None, ports: _Any = None, service_vlan_format: _Any = None, service_vid: _Any = None, service_pcp: _Any = None, service_dei: _Any = None, customer_vlan_format: _Any = None, customer_vid: _Any = None, customer_pcp: _Any = None, customer_dei: _Any = None, new_service_vid: _Any = None, new_customer_vid: _Any = None, pcp_propagation: _Any = None, swap_vids: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/ethernet/switch/ingress-vlan-translation/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, protocol=protocol, sa_learning=sa_learning, ports=ports, service_vlan_format=service_vlan_format, service_vid=service_vid, service_pcp=service_pcp, service_dei=service_dei, customer_vlan_format=customer_vlan_format, customer_vid=customer_vid, customer_pcp=customer_pcp, customer_dei=customer_dei, new_service_vid=new_service_vid, new_customer_vid=new_customer_vid, pcp_propagation=pcp_propagation, swap_vids=swap_vids, **kwargs)
