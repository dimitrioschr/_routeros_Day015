"""RouterOS CLI command ``/ip/ipsec/key/psk/reset``.

Built-in ``reset`` verb for menu ``/ip/ipsec/key/psk``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ip/ipsec/key/psk/reset'
__all__ = ['reset']


def reset(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ip/ipsec/key/psk/reset``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
