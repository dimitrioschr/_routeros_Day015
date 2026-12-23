"""RouterOS CLI command ``/app/cleanup``.

Stops the app and removes its containers, data, and network configuration. The app entry remains, disabled. This operation cannot be undone.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'app/cleanup'
__all__ = ['cleanup']


@_command(__routeros_path__)
def cleanup(*args: _Any, **kwargs: _Any) -> _Any:
    """Invoke ``/app/cleanup``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, **kwargs)
