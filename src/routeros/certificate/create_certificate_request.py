"""RouterOS CLI command ``/certificate/create-certificate-request``.

Create a certificate request and a private key from a template. Writes the files certificate-request.pem and certificate-requestkey.pem.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'certificate/create-certificate-request'
__all__ = ['create_certificate_request']


def create_certificate_request(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/certificate/create-certificate-request``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
