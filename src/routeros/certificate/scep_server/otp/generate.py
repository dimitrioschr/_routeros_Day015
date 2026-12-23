"""RouterOS CLI command ``/certificate/scep-server/otp/generate``.

RouterOS command reference for /certificate/scep-server/otp/generate.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'certificate/scep-server/otp/generate'
__all__ = ['generate']


@_command(__routeros_path__)
def generate(*args: _Any, minutes_valid: _Any = None, password: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/certificate/scep-server/otp/generate``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, minutes_valid=minutes_valid, password=password, **kwargs)
