"""RouterOS CLI command ``/certificate/scep-server/disable``.

Built-in ``disable`` verb for menu ``/certificate/scep-server``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'certificate/scep-server/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, ca_cert: _Any = None, next_ca_cert: _Any = None, path: _Any = None, days_valid: _Any = None, request_lifetime: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/certificate/scep-server/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, ca_cert=ca_cert, next_ca_cert=next_ca_cert, path=path, days_valid=days_valid, request_lifetime=request_lifetime, **kwargs)
