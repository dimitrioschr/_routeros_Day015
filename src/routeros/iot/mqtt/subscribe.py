"""RouterOS CLI command ``/iot/mqtt/subscribe``.

RouterOS command reference for /iot/mqtt/subscribe.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'iot/mqtt/subscribe'
__all__ = ['subscribe']


def subscribe(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/iot/mqtt/subscribe``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
