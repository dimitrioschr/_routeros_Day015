"""RouterOS CLI command ``/iot/bluetooth/scanners/advertisements/clear``.

RouterOS command reference for /iot/bluetooth/scanners/advertisements/clear.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'iot/bluetooth/scanners/advertisements/clear'
__all__ = ['clear']


def clear(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/iot/bluetooth/scanners/advertisements/clear``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
