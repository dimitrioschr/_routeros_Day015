"""RouterOS CLI command ``/user-manager/payment/find``.

Built-in ``find`` verb for menu ``/user-manager/payment``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'user-manager/payment/find'
__all__ = ['find']


def find(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/user-manager/payment/find``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
