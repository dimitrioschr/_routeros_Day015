"""RouterOS CLI command ``/system/package/apply-changes``.

Apply scheduled changes and reboot the device.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'system/package/apply-changes'
__all__ = ['apply_changes']


def apply_changes(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/system/package/apply-changes``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
