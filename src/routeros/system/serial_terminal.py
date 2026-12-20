"""RouterOS CLI command ``/system/serial-terminal``.

RouterOS command reference for /system/serial-terminal.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'system/serial-terminal'
__all__ = ['serial_terminal']


def serial_terminal(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/system/serial-terminal``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
