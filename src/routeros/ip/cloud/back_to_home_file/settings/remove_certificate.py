"""RouterOS CLI command ``/ip/cloud/back-to-home-file/settings/remove-certificate``.

Deletes the File Share certificate from /certificate. It works only when no share exists; otherwise, it fails with cannot remove certificate while file shares active. The next share requests a new certificate. See...
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ip/cloud/back-to-home-file/settings/remove-certificate'
__all__ = ['remove_certificate']


def remove_certificate(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ip/cloud/back-to-home-file/settings/remove-certificate``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
