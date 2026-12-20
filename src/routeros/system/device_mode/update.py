"""RouterOS CLI command ``/system/device-mode/update``.

Starts a device-mode configuration change. The change activates after a button press or power cycle and reboots the device; if it is not confirmed within activation-timeout, it is canceled. A regular reboot also...
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'system/device-mode/update'
__all__ = ['update']


def update(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/system/device-mode/update``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
