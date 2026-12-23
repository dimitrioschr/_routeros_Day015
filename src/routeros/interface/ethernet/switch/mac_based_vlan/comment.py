"""RouterOS CLI command ``/interface/ethernet/switch/mac-based-vlan/comment``.

Built-in ``comment`` verb for menu ``/interface/ethernet/switch/mac-based-vlan``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/ethernet/switch/mac-based-vlan/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, src_mac_address: _Any = None, new_service_vid: _Any = None, new_customer_vid: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/ethernet/switch/mac-based-vlan/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, src_mac_address=src_mac_address, new_service_vid=new_service_vid, new_customer_vid=new_customer_vid, **kwargs)
