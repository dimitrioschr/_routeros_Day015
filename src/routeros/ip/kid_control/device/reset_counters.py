"""RouterOS CLI command ``/ip/kid-control/device/reset-counters``.

Sets the bytes-down and bytes-up counters of the selected devices back to zero. See Kid Control.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ip/kid-control/device/reset-counters'
__all__ = ['reset_counters']


def reset_counters(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ip/kid-control/device/reset-counters``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
