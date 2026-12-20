"""RouterOS CLI command ``/ip/cloud/back-to-home-user/show-client-config``.

Prints the WireGuard configuration of a user and the same configuration as a QR code. Import it in a WireGuard app. Give the user by its number or with [find name=]; a name alone is a syntax error. The configuration...
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ip/cloud/back-to-home-user/show-client-config'
__all__ = ['show_client_config']


def show_client_config(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ip/cloud/back-to-home-user/show-client-config``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
