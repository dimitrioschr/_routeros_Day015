"""RouterOS CLI command ``/system/ptp/port/enable``.

Built-in ``enable`` verb for menu ``/system/ptp/port``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'system/ptp/port/enable'
__all__ = ['enable']


def enable(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/system/ptp/port/enable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
