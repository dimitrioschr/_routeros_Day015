"""RouterOS CLI command ``/tool/traceroute``.

Traces the path to a host: sends probes with a growing TTL and lists the routers that answer, with loss and round-trip statistics for each hop. The trace repeats every second until you stop it, until count rounds are...
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'tool/traceroute'
__all__ = ['traceroute']


def traceroute(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/tool/traceroute``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
