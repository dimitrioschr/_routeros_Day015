"""RouterOS CLI command ``/container/check-update``.

RouterOS command reference for /container/check-update.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'container/check-update'
__all__ = ['check_update']


@_command(__routeros_path__)
def check_update(*args: _Any, check_certificate: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/container/check-update``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, check_certificate=check_certificate, **kwargs)
