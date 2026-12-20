"""RouterOS CLI command ``/interface/pwr-line/leave``.

RouterOS command reference for /interface/pwr-line/leave.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/pwr-line/leave'
__all__ = ['leave']


def leave(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/pwr-line/leave``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
