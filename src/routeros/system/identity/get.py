"""RouterOS CLI command ``/system/identity/get``.

Built-in ``get`` verb for menu ``/system/identity``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/identity/get'
__all__ = ['get']


@_command(__routeros_path__)
def get(*args: _Any, name: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/identity/get``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, **kwargs)
