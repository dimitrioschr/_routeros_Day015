"""RouterOS CLI command ``/interface/wifi/security/multi-passphrase/enable``.

Built-in ``enable`` verb for menu ``/interface/wifi/security/multi-passphrase``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/wifi/security/multi-passphrase/enable'
__all__ = ['enable']


def enable(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/wifi/security/multi-passphrase/enable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
