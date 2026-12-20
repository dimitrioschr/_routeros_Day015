"""RouterOS CLI command ``/disk/smart-info``.

RouterOS command reference for /disk/smart-info.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'disk/smart-info'
__all__ = ['smart_info']


def smart_info(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/disk/smart-info``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
