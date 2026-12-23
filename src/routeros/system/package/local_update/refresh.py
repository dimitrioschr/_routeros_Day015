"""RouterOS CLI command ``/system/package/local-update/refresh``.

Refresh and check the list of available compatible (matching device architecture) packages on the local package server.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/package/local-update/refresh'
__all__ = ['refresh']


@_command(__routeros_path__)
def refresh(*args: _Any, download: _Any = None, source: _Any = None, name: _Any = None, version: _Any = None, status: _Any = None, completed: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/package/local-update/refresh``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, download=download, source=source, name=name, version=version, status=status, completed=completed, **kwargs)
