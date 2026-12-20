"""RouterOS CLI command ``/system/swos/reset-config``.

RouterOS command reference for /system/swos/reset-config.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'system/swos/reset-config'
__all__ = ['reset_config']


def reset_config(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/system/swos/reset-config``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
