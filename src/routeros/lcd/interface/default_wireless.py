"""RouterOS CLI command ``/lcd/interface/default-wireless``.

RouterOS command reference for /lcd/interface/default-wireless.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'lcd/interface/default-wireless'
__all__ = ['default_wireless']


def default_wireless(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/lcd/interface/default-wireless``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
