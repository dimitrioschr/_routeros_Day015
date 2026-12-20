"""RouterOS CLI command ``/app/settings/remove-certificate``.

Removes the certificate used for app HTTPS URLs.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'app/settings/remove-certificate'
__all__ = ['remove_certificate']


def remove_certificate(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/app/settings/remove-certificate``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
