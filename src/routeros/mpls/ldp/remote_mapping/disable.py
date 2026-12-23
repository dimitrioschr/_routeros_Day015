"""RouterOS CLI command ``/mpls/ldp/remote-mapping/disable``.

Built-in ``disable`` verb for menu ``/mpls/ldp/remote-mapping``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'mpls/ldp/remote-mapping/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, vrf: _Any = None, dst_address: _Any = None, label: _Any = None, nexthop: _Any = None, peer: _Any = None, path: _Any = None, pw_fec: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/mpls/ldp/remote-mapping/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, vrf=vrf, dst_address=dst_address, label=label, nexthop=nexthop, peer=peer, path=path, pw_fec=pw_fec, **kwargs)
