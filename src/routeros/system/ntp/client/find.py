"""RouterOS CLI command ``/system/ntp/client/find``.

Built-in ``find`` verb for menu ``/system/ntp/client``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'system/ntp/client/find'
__all__ = ['find']


def find(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/system/ntp/client/find``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
