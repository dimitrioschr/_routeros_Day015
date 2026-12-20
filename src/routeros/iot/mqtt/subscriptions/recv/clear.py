"""RouterOS CLI command ``/iot/mqtt/subscriptions/recv/clear``.

RouterOS command reference for /iot/mqtt/subscriptions/recv/clear.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'iot/mqtt/subscriptions/recv/clear'
__all__ = ['clear']


def clear(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/iot/mqtt/subscriptions/recv/clear``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
