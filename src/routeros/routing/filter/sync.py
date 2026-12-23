"""RouterOS CLI command ``/routing/filter/sync``.

RouterOS command reference for /routing/filter/sync.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'routing/filter/sync'
__all__ = ['sync']


@_command(__routeros_path__)
def sync(*args: _Any, **kwargs: _Any) -> _Any:
    """Invoke ``/routing/filter/sync``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, **kwargs)
