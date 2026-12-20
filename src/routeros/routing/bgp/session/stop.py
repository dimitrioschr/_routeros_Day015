"""RouterOS CLI command ``/routing/bgp/session/stop``.

Stop a BGP session and keep it down: the session gets the stopped flag, and the routes received on it are removed. Start it again with /routing/bgp/session/clear flag=stopped.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'routing/bgp/session/stop'
__all__ = ['stop']


def stop(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/routing/bgp/session/stop``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
