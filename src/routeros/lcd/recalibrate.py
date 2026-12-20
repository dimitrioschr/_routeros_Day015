"""RouterOS CLI command ``/lcd/recalibrate``.

RouterOS command reference for /lcd/recalibrate.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'lcd/recalibrate'
__all__ = ['recalibrate']


def recalibrate(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/lcd/recalibrate``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
