"""RouterOS CLI command ``/system/package/local-update/download``.

Download specific compatible (matching device architecture) packages that are available on the local package server. Downloaded packages are saved in the root directory.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'system/package/local-update/download'
__all__ = ['download']


def download(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/system/package/local-update/download``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
