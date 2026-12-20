"""RouterOS CLI command ``/routing/stats/process/kill``.

RouterOS command reference for /routing/stats/process/kill.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'routing/stats/process/kill'
__all__ = ['kill']


def kill(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/routing/stats/process/kill``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
