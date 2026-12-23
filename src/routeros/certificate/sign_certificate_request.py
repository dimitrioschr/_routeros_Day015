"""RouterOS CLI command ``/certificate/sign-certificate-request``.

RouterOS command reference for /certificate/sign-certificate-request.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'certificate/sign-certificate-request'
__all__ = ['sign_certificate_request']


@_command(__routeros_path__)
def sign_certificate_request(*args: _Any, ca: _Any = None, file_name: _Any = None, days_valid: _Any = None, digest_algorithm: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/certificate/sign-certificate-request``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, ca=ca, file_name=file_name, days_valid=days_valid, digest_algorithm=digest_algorithm, **kwargs)
