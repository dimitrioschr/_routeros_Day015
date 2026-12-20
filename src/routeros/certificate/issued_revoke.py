"""RouterOS CLI command ``/certificate/issued-revoke``.

Revoke a certificate issued by an authority on this router. The certificate is added to the revocation list of the authority.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'certificate/issued-revoke'
__all__ = ['issued_revoke']


def issued_revoke(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/certificate/issued-revoke``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
