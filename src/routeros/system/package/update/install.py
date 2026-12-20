"""RouterOS CLI command ``/system/package/update/install``.

Download and install the latest available RouterOS packages, followed by an automatic reboot.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'system/package/update/install'
__all__ = ['install']


def install(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/system/package/update/install``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
