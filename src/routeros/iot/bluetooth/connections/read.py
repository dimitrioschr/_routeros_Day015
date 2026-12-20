"""RouterOS CLI command ``/iot/bluetooth/connections/read``.

RouterOS command reference for /iot/bluetooth/connections/read.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'iot/bluetooth/connections/read'
__all__ = ['read']


def read(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/iot/bluetooth/connections/read``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
