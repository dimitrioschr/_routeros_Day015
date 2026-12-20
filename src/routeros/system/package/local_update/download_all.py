"""RouterOS CLI command ``/system/package/local-update/download-all``.

Download the packages from the local package server that are installed on the router and match its architecture. Downloaded packages are saved in the root directory and installed at the next reboot.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'system/package/local-update/download-all'
__all__ = ['download_all']


def download_all(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/system/package/local-update/download-all``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
