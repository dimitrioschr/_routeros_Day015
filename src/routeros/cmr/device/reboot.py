"""RouterOS CLI command ``/cmr/device/reboot``.

Reboots the selected devices. The command returns right away. When a device has restarted, the rebooted example alert rule logs rebooted, where is identity@address.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'cmr/device/reboot'
__all__ = ['reboot']


def reboot(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/cmr/device/reboot``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
