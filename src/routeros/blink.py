"""RouterOS CLI command ``/blink``.

Blink one of the LEDs on the device depending on the model. Most likely the USR LED.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'blink'
__all__ = ['blink']


def blink(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/blink``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
