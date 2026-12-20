"""RouterOS CLI command ``/certificate/export-certificate``.

RouterOS command reference for /certificate/export-certificate.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'certificate/export-certificate'
__all__ = ['export_certificate']


def export_certificate(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/certificate/export-certificate``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
