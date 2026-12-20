"""RouterOS CLI command ``/system/rtrace/stop``.

RouterOS command reference for /system/rtrace/stop.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'system/rtrace/stop'
__all__ = ['stop']


def stop(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/system/rtrace/stop``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
