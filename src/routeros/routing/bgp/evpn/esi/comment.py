"""RouterOS CLI command ``/routing/bgp/evpn/esi/comment``.

Built-in ``comment`` verb for menu ``/routing/bgp/evpn/esi``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'routing/bgp/evpn/esi/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, esi: _Any = None, bond: _Any = None, peers: _Any = None, bds: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/routing/bgp/evpn/esi/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, esi=esi, bond=bond, peers=peers, bds=bds, **kwargs)
