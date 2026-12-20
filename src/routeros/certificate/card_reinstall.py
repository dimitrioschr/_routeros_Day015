"""RouterOS CLI command ``/certificate/card-reinstall``.

RouterOS command reference for /certificate/card-reinstall.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'certificate/card-reinstall'
__all__ = ['card_reinstall']


def card_reinstall(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/certificate/card-reinstall``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
