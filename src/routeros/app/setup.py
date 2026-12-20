"""RouterOS CLI command ``/app/setup``.

Starts the interactive setup wizard. It selects the app disk, the LAN bridge, and the router IP address used for app URLs and port forwarding.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'app/setup'
__all__ = ['setup']


def setup(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/app/setup``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
