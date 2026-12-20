"""RouterOS CLI command ``/beep``.

Beep the built-in speaker. Supported only on devices with a beeper. Check device pages at mikrotik.com
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'beep'
__all__ = ['beep']


def beep(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/beep``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
