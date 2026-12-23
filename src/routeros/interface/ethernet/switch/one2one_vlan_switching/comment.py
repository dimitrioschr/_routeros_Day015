"""RouterOS CLI command ``/interface/ethernet/switch/one2one-vlan-switching/comment``.

Built-in ``comment`` verb for menu ``/interface/ethernet/switch/one2one-vlan-switching``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/ethernet/switch/one2one-vlan-switching/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, dst_port: _Any = None, service_vid: _Any = None, customer_vid: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/ethernet/switch/one2one-vlan-switching/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, dst_port=dst_port, service_vid=service_vid, customer_vid=customer_vid, **kwargs)
