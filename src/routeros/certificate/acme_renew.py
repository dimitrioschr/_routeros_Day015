"""RouterOS CLI command ``/certificate/acme-renew``.

Renew an existing ACME certificate.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'certificate/acme-renew'
__all__ = ['acme_renew']


def acme_renew(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/certificate/acme-renew``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
