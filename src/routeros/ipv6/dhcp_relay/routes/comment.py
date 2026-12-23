"""RouterOS CLI command ``/ipv6/dhcp-relay/routes/comment``.

Built-in ``comment`` verb for menu ``/ipv6/dhcp-relay/routes``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ipv6/dhcp-relay/routes/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, relay: _Any = None, prefix: _Any = None, peer_address: _Any = None, life_time: _Any = None, last_seen: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ipv6/dhcp-relay/routes/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, relay=relay, prefix=prefix, peer_address=peer_address, life_time=life_time, last_seen=last_seen, **kwargs)
