"""RouterOS CLI command ``/routing/bgp/session/refresh``.

Send route refresh to a specified BGP session. Is used to trigger re-sending all the routes from the remote peer.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'routing/bgp/session/refresh'
__all__ = ['refresh']


@_command(__routeros_path__)
def refresh(*args: _Any, afi: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/routing/bgp/session/refresh``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, afi=afi, **kwargs)
