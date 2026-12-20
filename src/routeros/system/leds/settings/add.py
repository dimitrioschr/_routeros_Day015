"""RouterOS CLI command ``/system/leds/settings/add``.

Built-in ``add`` verb for menu ``/system/leds/settings``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'system/leds/settings/add'
__all__ = ['add']


def add(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/system/leds/settings/add``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
