"""RouterOS CLI command ``/routing/rule/disable``.

Built-in ``disable`` verb for menu ``/routing/rule``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'routing/rule/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, src_address: _Any = None, dst_address: _Any = None, routing_mark: _Any = None, interface: _Any = None, action: _Any = None, table: _Any = None, min_prefix: _Any = None, vrf: _Any = None, realm: _Any = None, chain: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/routing/rule/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, src_address=src_address, dst_address=dst_address, routing_mark=routing_mark, interface=interface, action=action, table=table, min_prefix=min_prefix, vrf=vrf, realm=realm, chain=chain, **kwargs)
