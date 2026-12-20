"""RouterOS CLI command ``/certificate/scep-server/requests/grant``.

Approve a pending request.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'certificate/scep-server/requests/grant'
__all__ = ['grant']


def grant(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/certificate/scep-server/requests/grant``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
