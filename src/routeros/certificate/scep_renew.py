"""RouterOS CLI command ``/certificate/scep-renew``.

RouterOS command reference for /certificate/scep-renew.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'certificate/scep-renew'
__all__ = ['scep_renew']


def scep_renew(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/certificate/scep-renew``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
