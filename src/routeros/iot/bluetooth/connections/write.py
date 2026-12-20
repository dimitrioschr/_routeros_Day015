"""RouterOS CLI command ``/iot/bluetooth/connections/write``.

RouterOS command reference for /iot/bluetooth/connections/write.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'iot/bluetooth/connections/write'
__all__ = ['write']


def write(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/iot/bluetooth/connections/write``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
