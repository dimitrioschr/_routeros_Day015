"""RouterOS CLI command ``/app/update``.

Pulls the app images again, extracts them, and restarts the app.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'app/update'
__all__ = ['update']


@_command(__routeros_path__)
def update(*args: _Any, **kwargs: _Any) -> _Any:
    """Invoke ``/app/update``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, **kwargs)
