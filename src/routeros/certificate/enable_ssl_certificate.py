"""RouterOS CLI command ``/certificate/enable-ssl-certificate``.

Obsolete. The command ends with an error that points to /certificate/add-acme.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'certificate/enable-ssl-certificate'
__all__ = ['enable_ssl_certificate']


def enable_ssl_certificate(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/certificate/enable-ssl-certificate``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
