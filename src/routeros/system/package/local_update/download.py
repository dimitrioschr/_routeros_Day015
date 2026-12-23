"""RouterOS CLI command ``/system/package/local-update/download``.

Download specific compatible (matching device architecture) packages that are available on the local package server. Downloaded packages are saved in the root directory.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/package/local-update/download'
__all__ = ['download']


@_command(__routeros_path__)
def download(*args: _Any, download: _Any = None, source: _Any = None, name: _Any = None, version: _Any = None, status: _Any = None, completed: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/package/local-update/download``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, download=download, source=source, name=name, version=version, status=status, completed=completed, **kwargs)
