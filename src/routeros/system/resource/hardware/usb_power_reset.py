"""RouterOS CLI command ``/system/resource/hardware/usb-power-reset``.

RouterOS command reference for /system/resource/hardware/usb-power-reset.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'system/resource/hardware/usb-power-reset'
__all__ = ['usb_power_reset']


def usb_power_reset(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/system/resource/hardware/usb-power-reset``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
