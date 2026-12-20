"""RouterOS CLI command ``/user-manager/payment/set``.

Built-in ``set`` verb for menu ``/user-manager/payment``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'user-manager/payment/set'
__all__ = ['set']


def set(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/user-manager/payment/set``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
