"""RouterOS CLI command ``/system/ntp/monitor-peers``.

Continuously prints the client's view of its time sources, updating in place. Includes the local reference clock (127.127.1.0) when use-local-clock is enabled. See the NTP guide.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'system/ntp/monitor-peers'
__all__ = ['monitor_peers']


def monitor_peers(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/system/ntp/monitor-peers``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
