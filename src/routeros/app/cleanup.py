"""RouterOS CLI command ``/app/cleanup``.

Stops the app and removes its containers, data, and network configuration. The app entry remains, disabled. This operation cannot be undone.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'app/cleanup'
__all__ = ['cleanup']


def cleanup(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/app/cleanup``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
