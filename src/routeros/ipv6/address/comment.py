"""RouterOS CLI command ``/ipv6/address/comment``.

Built-in ``comment`` verb for menu ``/ipv6/address``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ipv6/address/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, address: _Any = None, from_pool: _Any = None, from_pool_policy: _Any = None, interface: _Any = None, eui_64: _Any = None, advertise: _Any = None, no_dad: _Any = None, auto_link_local: _Any = None, actual_interface: _Any = None, vrf: _Any = None, valid: _Any = None, preferred: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ipv6/address/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, address=address, from_pool=from_pool, from_pool_policy=from_pool_policy, interface=interface, eui_64=eui_64, advertise=advertise, no_dad=no_dad, auto_link_local=auto_link_local, actual_interface=actual_interface, vrf=vrf, valid=valid, preferred=preferred, **kwargs)
