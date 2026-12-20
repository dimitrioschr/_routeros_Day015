"""RouterOS CLI command ``/certificate/sign-certificate-request``.

RouterOS command reference for /certificate/sign-certificate-request.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'certificate/sign-certificate-request'
__all__ = ['sign_certificate_request']


def sign_certificate_request(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/certificate/sign-certificate-request``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
