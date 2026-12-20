"""RouterOS CLI command ``/system/backup/load``.

Loads a configuration saved with /system/backup/save from a backup file, then reboots the router after confirmation.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'system/backup/load'
__all__ = ['load']


def load(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/system/backup/load``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
