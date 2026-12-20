"""RouterOS CLI command ``/ip/ssh/regenerate-host-key``.

Generates new and replaces the current set of private keys (RSA, Ed25519 or ECDSA) on the router. Previously imported keys may stop working.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ip/ssh/regenerate-host-key'
__all__ = ['regenerate_host_key']


def regenerate_host_key(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ip/ssh/regenerate-host-key``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
