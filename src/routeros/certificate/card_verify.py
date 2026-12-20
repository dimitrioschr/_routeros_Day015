"""RouterOS CLI command ``/certificate/card-verify``.

RouterOS command reference for /certificate/card-verify.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'certificate/card-verify'
__all__ = ['card_verify']


def card_verify(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/certificate/card-verify``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
