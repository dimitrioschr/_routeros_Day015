"""RouterOS CLI command ``/task/terminate``.

RouterOS command reference for /task/terminate.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'task/terminate'
__all__ = ['terminate']


def terminate(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/task/terminate``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
