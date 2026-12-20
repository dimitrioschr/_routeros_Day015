"""RouterOS CLI command ``/ip/hotspot/walled-garden/reset-counters``.

The /ip/hotspot/walled-garden/reset-counters command sets the hits counter of the selected rules to zero.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ip/hotspot/walled-garden/reset-counters'
__all__ = ['reset_counters']


def reset_counters(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ip/hotspot/walled-garden/reset-counters``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
