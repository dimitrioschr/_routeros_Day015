"""RouterOS CLI command ``/ip/ipsec/peer/set``.

Built-in ``set`` verb for menu ``/ip/ipsec/peer``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ip/ipsec/peer/set'
__all__ = ['set']


def set(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ip/ipsec/peer/set``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
