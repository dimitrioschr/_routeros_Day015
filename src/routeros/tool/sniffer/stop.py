"""RouterOS CLI command ``/tool/sniffer/stop``.

Stops the sniffer. The captured packets stay in memory for 10 minutes, or until the next start: list them in packet, protocol, host and connection, or write them to a file with save.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'tool/sniffer/stop'
__all__ = ['stop']


def stop(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/tool/sniffer/stop``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
