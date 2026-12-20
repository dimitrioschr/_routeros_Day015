"""RouterOS CLI command ``/routing/bgp/session/refresh``.

Send route refresh to a specified BGP session. Is used to trigger re-sending all the routes from the remote peer.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'routing/bgp/session/refresh'
__all__ = ['refresh']


def refresh(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/routing/bgp/session/refresh``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
