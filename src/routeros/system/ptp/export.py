"""RouterOS CLI command ``/system/ptp/export``.

Built-in ``export`` verb for menu ``/system/ptp``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'system/ptp/export'
__all__ = ['export']


def export(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/system/ptp/export``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
