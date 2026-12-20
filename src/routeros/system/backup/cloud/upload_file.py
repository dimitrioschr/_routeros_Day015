"""RouterOS CLI command ``/system/backup/cloud/upload-file``.

Uploads an AES-encrypted backup to this device's slot on the cloud server. When the slot is used, the upload fails with Server error: All slots used. Delete file to free up space., unless replace names the stored backup.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'system/backup/cloud/upload-file'
__all__ = ['upload_file']


def upload_file(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/system/backup/cloud/upload-file``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
