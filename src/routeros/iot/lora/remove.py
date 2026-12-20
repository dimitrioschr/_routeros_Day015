"""RouterOS CLI command ``/iot/lora/remove``.

Built-in ``remove`` verb for menu ``/iot/lora``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'iot/lora/remove'
__all__ = ['remove']


def remove(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/iot/lora/remove``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
