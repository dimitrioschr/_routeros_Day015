"""RouterOS CLI command ``/ip/ipsec/active-peers/kill-connections``.

Manually disconnects all remote peers.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ip/ipsec/active-peers/kill-connections'
__all__ = ['kill_connections']


def kill_connections(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ip/ipsec/active-peers/kill-connections``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
