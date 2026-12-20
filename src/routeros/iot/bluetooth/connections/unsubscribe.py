"""RouterOS CLI command ``/iot/bluetooth/connections/unsubscribe``.

RouterOS command reference for /iot/bluetooth/connections/unsubscribe.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'iot/bluetooth/connections/unsubscribe'
__all__ = ['unsubscribe']


def unsubscribe(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/iot/bluetooth/connections/unsubscribe``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
