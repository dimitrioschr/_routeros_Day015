"""RouterOS CLI command ``/system/package/update/download``.

Download the latest available RouterOS packages without installing. A manual reboot is required to apply the update.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'system/package/update/download'
__all__ = ['download']


def download(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/system/package/update/download``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
