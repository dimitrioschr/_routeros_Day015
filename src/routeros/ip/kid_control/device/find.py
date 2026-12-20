"""RouterOS CLI command ``/ip/kid-control/device/find``.

Built-in ``find`` verb for menu ``/ip/kid-control/device``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ip/kid-control/device/find'
__all__ = ['find']


def find(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ip/kid-control/device/find``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
