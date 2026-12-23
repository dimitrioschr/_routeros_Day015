"""RouterOS CLI command ``/certificate/card-verify``.

RouterOS command reference for /certificate/card-verify.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'certificate/card-verify'
__all__ = ['card_verify']


@_command(__routeros_path__)
def card_verify(*args: _Any, pin: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/certificate/card-verify``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, pin=pin, **kwargs)
