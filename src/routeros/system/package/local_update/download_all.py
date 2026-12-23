"""RouterOS CLI command ``/system/package/local-update/download-all``.

Download the packages from the local package server that are installed on the router and match its architecture. Downloaded packages are saved in the root directory and installed at the next reboot.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/package/local-update/download-all'
__all__ = ['download_all']


@_command(__routeros_path__)
def download_all(*args: _Any, download_beta: _Any = None, reboot_after_download: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/package/local-update/download-all``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, download_beta=download_beta, reboot_after_download=reboot_after_download, **kwargs)
