"""RouterOS CLI command ``/interface/wifi/radio/settings/enable``.

Built-in ``enable`` verb for menu ``/interface/wifi/radio/settings``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/wifi/radio/settings/enable'
__all__ = ['enable']


def enable(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/wifi/radio/settings/enable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
