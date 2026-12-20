"""RouterOS CLI command ``/iot/bluetooth/connections/subscribe``.

RouterOS command reference for /iot/bluetooth/connections/subscribe.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'iot/bluetooth/connections/subscribe'
__all__ = ['subscribe']


def subscribe(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/iot/bluetooth/connections/subscribe``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
