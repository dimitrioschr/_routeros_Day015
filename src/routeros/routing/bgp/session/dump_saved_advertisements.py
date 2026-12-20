"""RouterOS CLI command ``/routing/bgp/session/dump-saved-advertisements``.

Dump saved advertisements from specified BGP session in the \\.pcap file. Requires output.keep-sent-attributes=yes on the connection. Without it, the command fails with output.keep-sent-attributes not enabled.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'routing/bgp/session/dump-saved-advertisements'
__all__ = ['dump_saved_advertisements']


def dump_saved_advertisements(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/routing/bgp/session/dump-saved-advertisements``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
