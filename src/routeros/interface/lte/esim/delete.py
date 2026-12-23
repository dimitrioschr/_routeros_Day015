"""RouterOS CLI command ``/interface/lte/esim/delete``.

RouterOS command reference for /interface/lte/esim/delete.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/lte/esim/delete'
__all__ = ['delete']


@_command(__routeros_path__)
def delete(*args: _Any, force_delete: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/lte/esim/delete``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, force_delete=force_delete, **kwargs)
