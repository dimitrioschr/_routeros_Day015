"""RouterOS CLI command ``/system/script/job/set``.

Built-in ``set`` verb for menu ``/system/script/job``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'system/script/job/set'
__all__ = ['set']


def set(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/system/script/job/set``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
