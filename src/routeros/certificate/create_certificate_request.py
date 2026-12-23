"""RouterOS CLI command ``/certificate/create-certificate-request``.

Create a certificate request and a private key from a template. Writes the files certificate-request.pem and certificate-requestkey.pem.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'certificate/create-certificate-request'
__all__ = ['create_certificate_request']


@_command(__routeros_path__)
def create_certificate_request(*args: _Any, template: _Any = None, key_passphrase: _Any = None, challenge_passphrase: _Any = None, progress: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/certificate/create-certificate-request``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, template=template, key_passphrase=key_passphrase, challenge_passphrase=challenge_passphrase, progress=progress, **kwargs)
