"""RouterOS CLI command ``/system/resource/hardware/reset-overcurrent``.

RouterOS command reference for /system/resource/hardware/reset-overcurrent.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'system/resource/hardware/reset-overcurrent'
__all__ = ['reset_overcurrent']


def reset_overcurrent(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/system/resource/hardware/reset-overcurrent``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
