"""RouterOS CLI command ``/ip/ipsec/key/psk/generate``.

RouterOS command reference for /ip/ipsec/key/psk/generate.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ip/ipsec/key/psk/generate'
__all__ = ['generate']


def generate(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ip/ipsec/key/psk/generate``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
