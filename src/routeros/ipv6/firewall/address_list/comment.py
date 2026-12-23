"""RouterOS CLI command ``/ipv6/firewall/address-list/comment``.

Built-in ``comment`` verb for menu ``/ipv6/firewall/address-list``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ipv6/firewall/address-list/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, list: _Any = None, address: _Any = None, timeout: _Any = None, dynamic: _Any = None, creation_time: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ipv6/firewall/address-list/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, list=list, address=address, timeout=timeout, dynamic=dynamic, creation_time=creation_time, **kwargs)
