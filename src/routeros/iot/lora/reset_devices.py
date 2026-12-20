"""RouterOS CLI command ``/iot/lora/reset-devices``.

RouterOS command reference for /iot/lora/reset-devices.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'iot/lora/reset-devices'
__all__ = ['reset_devices']


def reset_devices(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/iot/lora/reset-devices``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
