"""RouterOS CLI command ``/system/package/disable``.

Schedule the package to be disabled after the next reboot. No features provided by the package will be accessible.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'system/package/disable'
__all__ = ['disable']


def disable(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/system/package/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
