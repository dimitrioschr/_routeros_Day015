"""RouterOS CLI command ``/system/backup/cloud/download-file``.

Downloads a backup from the cloud server: this device's backup by its number in the list (number=0), or any backup by its secret-download-key.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'system/backup/cloud/download-file'
__all__ = ['download_file']


def download_file(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/system/backup/cloud/download-file``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
