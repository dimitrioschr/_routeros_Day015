"""RouterOS CLI command ``/ip/hotspot/user/reset-counters``.

The /ip/hotspot/user/reset-counters command sets the uptime, byte, and packet counters of the selected users to zero. A user who has reached limit-uptime or a byte limit can log in again after it.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ip/hotspot/user/reset-counters'
__all__ = ['reset_counters']


def reset_counters(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ip/hotspot/user/reset-counters``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
