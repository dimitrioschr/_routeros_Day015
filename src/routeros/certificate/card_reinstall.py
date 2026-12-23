"""RouterOS CLI command ``/certificate/card-reinstall``.

RouterOS command reference for /certificate/card-reinstall.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'certificate/card-reinstall'
__all__ = ['card_reinstall']


@_command(__routeros_path__)
def card_reinstall(*args: _Any, pin: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/certificate/card-reinstall``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, pin=pin, **kwargs)
