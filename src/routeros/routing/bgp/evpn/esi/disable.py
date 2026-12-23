"""RouterOS CLI command ``/routing/bgp/evpn/esi/disable``.

Built-in ``disable`` verb for menu ``/routing/bgp/evpn/esi``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'routing/bgp/evpn/esi/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, esi: _Any = None, bond: _Any = None, peers: _Any = None, bds: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/routing/bgp/evpn/esi/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, esi=esi, bond=bond, peers=peers, bds=bds, **kwargs)
